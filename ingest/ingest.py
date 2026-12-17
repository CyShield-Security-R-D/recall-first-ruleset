#!/usr/bin/env python3
"""Normalize permissive upstream SAST rules into the vygl-rules tree.

Pipeline (per docs + project plan):
  1. discover  — walk a vendored source, find rule.yaml + paired test fixture
  2. license   — HARD gate: accept only MIT / Apache-2.0 (per-file header or repo
                 default); reject GPL/LGPL/Commons-Clause/EE and anything unknown
  3. validate  — structural contract (reuses lint.validate_structural / no-nulls)
  4. re-id     — vygl.<lang>.<category>.<name>, stable + unique
  5. normalize — cwe→list, owasp→list, synthesize confidence, map severity, stamp
                 provenance (vygl_source / vygl_source_id / vygl_license)
  6. dedup     — drop rules whose normalized detection body is identical to one seen
  7. fixtures  — copy the paired test file, rewrite ruleid:/ok: annotations old→new
  8. emit      — write rules/<lang>/<cat>/<name>.yaml + fixture; update ATTRIBUTION
                 (counts + SHA), copy upstream LICENSE, regenerate NOTICE

Idempotent: re-running reproduces the same tree. Run from the repo root:
    python ingest/ingest.py            # ingest all configured sources
    python ingest/ingest.py --report   # discover + gate only, write nothing
"""

from __future__ import annotations

import hashlib
import os
import re
import shutil
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lint import VALID_LANGS, has_none_recursive, validate_structural  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(REPO, "vendor")
RULES_OUT = os.path.join(REPO, "rules")
LICENSES_OUT = os.path.join(REPO, "THIRD-PARTY-LICENSES")

# Canonical fixture extension per engine language (must be in lint.LANG_EXTS).
LANG_EXT = {
    "python": ".py", "javascript": ".js", "typescript": ".ts", "java": ".java",
    "go": ".go", "ruby": ".rb", "php": ".php", "csharp": ".cs", "c": ".c",
    "cpp": ".cpp", "rust": ".rs", "swift": ".swift", "kotlin": ".kt",
    "scala": ".scala", "solidity": ".sol",
}
COMMENT = {  # line-comment token per language, for sanity (not strictly needed)
    "python": "#", "ruby": "#",
}

# --- license gate -----------------------------------------------------------
ACCEPT = ("MIT", "Apache")          # substrings that mark a permissive header
REJECT = ("GPL", "LGPL", "Commons Clause", "EE License", "CC BY")


def classify_license(header: str | None, repo_default: str | None) -> str | None:
    """Return a normalized permissive license name, or None if not allowed."""
    text = header or repo_default or ""
    for bad in REJECT:
        if bad.lower() in text.lower():
            return None
    if "apache" in text.lower():
        return "Apache-2.0"
    if "mit" in text.lower():
        return "MIT"
    return None


# --- CWE metadata -----------------------------------------------------------
# Titles for the CWEs our seed sources actually use (extend as coverage grows).
# Vygl's category extractor keys off metadata.cwe, so the "CWE-NNN: Title" form
# is preferred over a bare id.
CWE_TITLES = {
    22: "Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')",
    78: "Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')",
    79: "Improper Neutralization of Input During Web Page Generation ('Cross-site Scripting')",
    89: "Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')",
    94: "Improper Control of Generation of Code ('Code Injection')",
    119: "Improper Restriction of Operations within the Bounds of a Memory Buffer",
    120: "Buffer Copy without Checking Size of Input ('Classic Buffer Overflow')",
    134: "Use of Externally-Controlled Format String",
    190: "Integer Overflow or Wraparound",
    200: "Exposure of Sensitive Information to an Unauthorized Actor",
    250: "Execution with Unnecessary Privileges",
    295: "Improper Certificate Validation",
    326: "Inadequate Encryption Strength",
    327: "Use of a Broken or Risky Cryptographic Algorithm",
    328: "Use of Weak Hash",
    330: "Use of Insufficiently Random Values",
    338: "Use of Cryptographically Weak Pseudo-Random Number Generator (PRNG)",
    347: "Improper Verification of Cryptographic Signature",
    367: "Time-of-check Time-of-use (TOCTOU) Race Condition",
    377: "Insecure Temporary File",
    415: "Double Free",
    416: "Use After Free",
    476: "NULL Pointer Dereference",
    489: "Active Debug Code",
    502: "Deserialization of Untrusted Data",
    611: "Improper Restriction of XML External Entity Reference",
    676: "Use of Potentially Dangerous Function",
    732: "Incorrect Permission Assignment for Critical Resource",
    787: "Out-of-bounds Write",
    798: "Use of Hard-coded Credentials",
    915: "Improperly Controlled Modification of Dynamically-Determined Object Attributes",
    918: "Server-Side Request Forgery (SSRF)",
}
# Coarse CWE → category bucket (the third id segment + output subdir).
CWE_CATEGORY = {
    22: "path-traversal", 78: "injection", 79: "xss", 89: "injection",
    94: "injection", 119: "memory", 120: "memory", 134: "format-string",
    190: "memory", 200: "info-exposure", 250: "authorization", 295: "crypto",
    326: "crypto", 327: "crypto", 328: "crypto", 330: "crypto", 338: "crypto",
    347: "crypto", 367: "race", 377: "filesystem", 415: "memory", 416: "memory",
    476: "memory", 489: "audit", 502: "deserialization", 611: "xxe",
    676: "dangerous-api", 732: "authorization", 787: "memory", 798: "secrets",
    915: "injection", 918: "ssrf",
}

SEV_FROM_SECURITY = {"critical": "ERROR", "high": "ERROR", "medium": "WARNING", "low": "INFO"}


def slugify(s: str) -> str:
    s = s.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return re.sub(r"-+", "-", s).strip("-")


def cwe_ids(meta: dict) -> list[int]:
    raw = meta.get("cwe")
    items = raw if isinstance(raw, list) else [raw] if raw else []
    out = []
    for item in items:
        m = re.search(r"(\d+)", str(item))
        if m:
            out.append(int(m.group(1)))
    return out


def normalize_cwe(ids: list[int]) -> list[str]:
    out = []
    for n in ids:
        title = CWE_TITLES.get(n)
        out.append(f"CWE-{n}: {title}" if title else f"CWE-{n}")
    return out


# Authoritative-ish CWE -> OWASP Top-10 (2021) crosswalk, restricted to the
# CWEs this pipeline actually vendors. Used only when the upstream rule ships
# no OWASP tag: we DERIVE the category from the CWE instead of fabricating one.
# OWASP 2021 dropped DoS/memory categories, so those CWEs map to A04 (Insecure
# Design) as the honest generic bucket — never A06, which specifically means
# "outdated dependency" and is wrong for a code-level bug.
OWASP_2021 = {
    "A01": "A01:2021 - Broken Access Control",
    "A02": "A02:2021 - Cryptographic Failures",
    "A03": "A03:2021 - Injection",
    "A04": "A04:2021 - Insecure Design",
    "A05": "A05:2021 - Security Misconfiguration",
    "A06": "A06:2021 - Vulnerable and Outdated Components",
    "A07": "A07:2021 - Identification and Authentication Failures",
    "A08": "A08:2021 - Software and Data Integrity Failures",
    "A09": "A09:2021 - Security Logging and Monitoring Failures",
    "A10": "A10:2021 - Server-Side Request Forgery (SSRF)",
}
CWE_TO_OWASP = {
    # A01 Broken Access Control
    22: "A01", 23: "A01", 35: "A01", 59: "A01", 200: "A01", 201: "A01",
    276: "A01", 284: "A01", 285: "A01", 352: "A01", 425: "A01", 497: "A01",
    538: "A01", 552: "A01", 601: "A01", 639: "A01", 668: "A01", 862: "A01",
    863: "A01", 913: "A01", 922: "A01", 1275: "A01",
    # A02 Cryptographic Failures
    261: "A02", 296: "A02", 310: "A02", 319: "A02", 321: "A02", 322: "A02",
    323: "A02", 324: "A02", 325: "A02", 326: "A02", 327: "A02", 328: "A02",
    329: "A02", 330: "A02", 331: "A02", 335: "A02", 336: "A02", 337: "A02",
    338: "A02", 347: "A02", 523: "A02", 916: "A02", 1104: "A06",
    # A03 Injection (incl. XSS, EL/OGNL, memory-corruption from untrusted input)
    74: "A03", 77: "A03", 78: "A03", 79: "A03", 80: "A03", 83: "A03",
    87: "A03", 88: "A03", 89: "A03", 90: "A03", 91: "A03", 93: "A03",
    94: "A03", 95: "A03", 96: "A03", 97: "A03", 98: "A03", 99: "A03",
    113: "A03", 116: "A03", 120: "A03", 125: "A03", 470: "A03", 471: "A03",
    564: "A03", 610: "A03", 643: "A03", 644: "A03", 652: "A03", 787: "A03",
    789: "A03", 917: "A03",
    # A04 Insecure Design (memory hygiene, unsafe primitives, DoS have no 2021 home)
    73: "A04", 119: "A04", 131: "A04", 170: "A04", 183: "A04", 400: "A04",
    434: "A04", 501: "A04", 522: "A04", 602: "A04", 704: "A04", 822: "A04",
    1333: "A04",
    # A05 Security Misconfiguration
    16: "A05", 260: "A05", 315: "A05", 520: "A05", 611: "A05", 614: "A05",
    756: "A05", 776: "A05", 942: "A05", 1004: "A05", 1032: "A05", 1174: "A05",
    # A06 Vulnerable and Outdated Components
    937: "A06", 1035: "A06",
    # A07 Identification and Authentication Failures
    255: "A07", 259: "A07", 287: "A07", 288: "A07", 290: "A07", 294: "A07",
    295: "A07", 297: "A07", 306: "A07", 307: "A07", 384: "A07", 521: "A07",
    613: "A07", 620: "A07", 640: "A07", 798: "A07", 940: "A07",
    # A08 Software and Data Integrity Failures
    345: "A08", 353: "A08", 426: "A08", 494: "A08", 502: "A08", 565: "A08",
    784: "A08", 829: "A08", 830: "A08", 915: "A08",
    # A09 Security Logging and Monitoring Failures
    117: "A09", 223: "A09", 532: "A09", 778: "A09",
    # A10 SSRF
    918: "A10",
}


def owasp_from_cwe(ids: list[int]) -> list[str]:
    """Derive OWASP 2021 tag(s) from CWE ids. Falls back to A04 (Insecure
    Design) — the honest generic bucket — rather than fabricating A06."""
    cats = []
    for n in ids:
        cat = CWE_TO_OWASP.get(n)
        if cat and cat not in cats:
            cats.append(cat)
    if not cats:
        cats = ["A04"]
    return [OWASP_2021[c] for c in cats]


# --- source configs ---------------------------------------------------------
# Each source describes how to find its rules and where their license lives.
SOURCES = [
    {
        "id": "gitlab-sast-rules",
        "name": "GitLab SAST rules",
        "repo": "https://gitlab.com/gitlab-org/security-products/sast-rules",
        "dir": os.path.join(VENDOR, "gitlab-sast-rules"),
        "license_mode": "header",          # per-file `# License:` comment
        # walk only the top-level per-language source dirs (NOT rules/, which is
        # the LGPL/Commons-Clause-heavy assembled output we must avoid)
        "lang_dirs": ["python", "javascript", "java", "go", "csharp"],
        "license_file": "LICENSE",
    },
    {
        "id": "0xdea-semgrep-rules",
        "name": "0xdea semgrep-rules (Marco Ivaldi)",
        "repo": "https://github.com/0xdea/semgrep-rules",
        "dir": os.path.join(VENDOR, "0xdea-semgrep-rules"),
        "license_mode": "repo",
        "repo_license": "MIT",
        "lang_dirs": ["rules/c"],          # skip rules/generic (no engine lang)
        "license_file": "LICENSE",
    },
]


def read_license_header(path: str) -> str | None:
    try:
        with open(path, encoding="utf-8", errors="ignore") as f:
            for _ in range(8):
                line = f.readline()
                if not line:
                    break
                m = re.search(r"#\s*License:\s*(.+)", line)
                if m:
                    return m.group(1).strip()
    except OSError:
        pass
    return None


def find_fixture(yaml_path: str) -> str | None:
    """Find the paired test file beside a rule (same stem, source extension)."""
    stem = os.path.splitext(yaml_path)[0]
    for ext in (".py", ".js", ".ts", ".java", ".go", ".cs", ".c", ".cpp",
                ".rb", ".php", ".kt", ".scala"):
        if os.path.isfile(stem + ext):
            return stem + ext
    return None


def detection_fingerprint(rule: dict) -> str:
    """Hash the detection body (everything but id/message/metadata)."""
    body = {k: v for k, v in rule.items() if k not in ("id", "message", "metadata", "severity")}
    return hashlib.sha256(yaml.dump(body, sort_keys=True).encode()).hexdigest()


def rewrite_annotations(text: str, old_id: str, new_id: str) -> str:
    return text.replace(old_id, new_id)


def process_source(src: dict, emit: bool, stats: dict, seen_bodies: dict, used_ids: set):
    base = src["dir"]
    if not os.path.isdir(base):
        print(f"  ! source not cloned: {base}")
        return []
    repo_license = src.get("repo_license")
    emitted = []

    for lang_dir in src["lang_dirs"]:
        root = os.path.join(base, lang_dir)
        for dirpath, _dirs, files in os.walk(root):
            if any(p in dirpath.lower() for p in ("/spec", "/qa", "/.git", "/test")):
                continue
            for fname in sorted(files):
                if not fname.endswith((".yml", ".yaml")):
                    continue
                ypath = os.path.join(dirpath, fname)
                stats["seen"] += 1

                # 2. license gate
                header = read_license_header(ypath) if src["license_mode"] == "header" else None
                lic = classify_license(header, repo_license)
                if not lic:
                    stats["rejected_license"] += 1
                    continue

                try:
                    with open(ypath, encoding="utf-8", errors="ignore") as f:
                        data = yaml.safe_load(f)
                except yaml.YAMLError:
                    stats["parse_error"] += 1
                    continue
                if not isinstance(data, dict) or not isinstance(data.get("rules"), list):
                    continue
                if len(data["rules"]) != 1:
                    stats["skipped_multirule"] += 1   # M1: one-rule files only
                    continue

                rule = data["rules"][0]
                if not isinstance(rule, dict):
                    continue

                # 3. structural validate (mirror of Vygl's contract)
                if validate_structural(rule) is not None:
                    stats["invalid"] += 1
                    continue

                langs = rule.get("languages") or []
                lang = str(langs[0]).lower() if langs else ""
                if lang not in VALID_LANGS or lang not in LANG_EXT:
                    stats["unsupported_lang"] += 1
                    continue

                fixture = find_fixture(ypath)
                if not fixture:
                    stats["no_fixture"] += 1
                    continue

                old_id = rule["id"]
                meta = rule.get("metadata") if isinstance(rule.get("metadata"), dict) else {}
                ids = cwe_ids(meta)
                primary = ids[0] if ids else None

                # 4. re-id
                # category: upstream ruleclass subdir (gitlab) → else CWE bucket → security
                sub = os.path.relpath(dirpath, root)
                sub_seg = sub.split(os.sep)[0] if sub not in (".", "") else ""
                category = (slugify(sub_seg) if sub_seg
                            else CWE_CATEGORY.get(primary, "security"))
                name = slugify(re.sub(r"^rule-", "", os.path.splitext(fname)[0]))
                new_id = f"vygl.{lang}.{category}.{name}"
                n = 2
                while new_id in used_ids:
                    new_id = f"vygl.{lang}.{category}.{name}-{n}"
                    n += 1
                used_ids.add(new_id)

                # 5. normalize metadata
                owasp = meta.get("owasp")
                owasp = owasp if isinstance(owasp, list) else [owasp] if owasp else []
                sec = str(meta.get("security-severity", "")).lower()
                conf = str(meta.get("confidence", "")).upper()
                if conf not in ("HIGH", "MEDIUM", "LOW"):
                    conf = {"high": "HIGH", "critical": "HIGH", "medium": "MEDIUM",
                            "low": "LOW"}.get(sec, "MEDIUM")
                sev = str(rule.get("severity", "")).upper()
                if sev not in ("ERROR", "WARNING", "INFO"):
                    sev = SEV_FROM_SECURITY.get(sec, "WARNING")

                new_meta = {k: v for k, v in meta.items()
                            if k not in ("cwe", "owasp", "confidence")}
                new_meta["cwe"] = normalize_cwe(ids)
                if not new_meta["cwe"]:
                    # no CWE upstream → can't satisfy the metadata contract cleanly
                    stats["no_cwe"] += 1
                    used_ids.discard(new_id)
                    continue
                # Derive the OWASP category from the CWE when upstream ships
                # none — never fabricate a blanket A06 (see owasp_from_cwe).
                new_meta["owasp"] = owasp or owasp_from_cwe(ids)
                new_meta["confidence"] = conf
                new_meta.setdefault("category", "security")
                new_meta["vygl_provenance"] = "vendored"
                new_meta["vygl_source"] = src["id"]
                new_meta["vygl_source_id"] = old_id
                new_meta["vygl_license"] = lic

                rule["id"] = new_id
                rule["severity"] = sev
                rule["metadata"] = new_meta
                rule = {k: v for k, v in rule.items() if v is not None}
                if has_none_recursive(rule):
                    rule = strip_nulls(rule)

                # 7 (pre-emit): the fixture must yield a verifiable true positive
                # after annotation rewrite, else we can't test the rule — skip it.
                try:
                    with open(fixture, encoding="utf-8", errors="ignore") as ff:
                        fx = rewrite_annotations(ff.read(), old_id, new_id)
                except OSError:
                    fx = ""
                if not re.search(r"ruleid:\s*[^\n]*" + re.escape(new_id), fx):
                    stats["unverifiable_fixture"] += 1
                    used_ids.discard(new_id)
                    continue

                # 6. dedup by detection body
                fp = detection_fingerprint(rule)
                if fp in seen_bodies:
                    stats["dup"] += 1
                    used_ids.discard(new_id)
                    continue
                seen_bodies[fp] = new_id

                emitted.append({
                    "new_id": new_id, "lang": lang, "category": category, "name": name,
                    "rule": rule, "fixture": fixture, "old_id": old_id, "license": lic,
                    "source": src["id"],
                })

    return emitted


def strip_nulls(obj):
    if isinstance(obj, dict):
        return {k: strip_nulls(v) for k, v in obj.items() if v is not None}
    if isinstance(obj, list):
        return [strip_nulls(v) for v in obj if v is not None]
    return obj


def write_rule(item: dict):
    out_dir = os.path.join(RULES_OUT, item["lang"], item["category"])
    os.makedirs(out_dir, exist_ok=True)
    base = os.path.join(out_dir, item["name"])
    # collision on filename within the same dir (different id suffix) — disambiguate
    suffix = ""
    if item["new_id"].rsplit(".", 1)[-1] != item["name"]:
        suffix = "-" + item["new_id"].rsplit("-", 1)[-1]
    rule_path = base + suffix + ".yaml"
    with open(rule_path, "w", encoding="utf-8") as f:
        yaml.dump({"rules": [item["rule"]]}, f, default_flow_style=False, sort_keys=False, allow_unicode=True)
    # fixture: copy + rewrite annotations, canonical extension, matching stem
    ext = LANG_EXT[item["lang"]]
    fix_path = base + suffix + ext
    with open(item["fixture"], encoding="utf-8", errors="ignore") as f:
        text = f.read()
    text = rewrite_annotations(text, item["old_id"], item["new_id"])
    with open(fix_path, "w", encoding="utf-8") as f:
        f.write(text)


def update_attribution(src_counts: dict):
    apath = os.path.join(REPO, "ATTRIBUTION.yaml")
    with open(apath, encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    by_id = {s["id"]: s for s in (data.get("sources") or [])}
    for src in SOURCES:
        if src_counts.get(src["id"], 0) == 0:
            continue
        sha = git_sha(src["dir"])
        entry = by_id.get(src["id"], {})
        entry.update({
            "id": src["id"], "name": src["name"], "repo": src["repo"],
            "commit": sha, "license_file": f"THIRD-PARTY-LICENSES/{src['id']}/LICENSE",
            "rule_count": src_counts[src["id"]],
        })
        entry["license"] = "MIT / Apache-2.0 (per-file)" if src["license_mode"] == "header" else src.get("repo_license")
        by_id[src["id"]] = entry
    data["sources"] = [by_id[k] for k in sorted(by_id)]
    with open(apath, "w", encoding="utf-8") as f:
        yaml.dump(data, f, default_flow_style=False, sort_keys=False, allow_unicode=True)


def copy_licenses():
    for src in SOURCES:
        lf = os.path.join(src["dir"], src["license_file"])
        if os.path.isfile(lf):
            out = os.path.join(LICENSES_OUT, src["id"])
            os.makedirs(out, exist_ok=True)
            shutil.copyfile(lf, os.path.join(out, "LICENSE"))


def git_sha(repo_dir: str) -> str | None:
    try:
        return subprocess.check_output(
            ["git", "-C", repo_dir, "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        return None


def main() -> int:
    report_only = "--report" in sys.argv
    stats = {k: 0 for k in ("seen", "rejected_license", "parse_error", "invalid",
                            "unsupported_lang", "no_fixture", "unverifiable_fixture",
                            "skipped_multirule", "no_cwe", "dup")}
    seen_bodies: dict = {}
    used_ids: set = set()
    all_items = []
    src_counts: dict = {}

    for src in SOURCES:
        print(f"== {src['id']} ==")
        items = process_source(src, not report_only, stats, seen_bodies, used_ids)
        src_counts[src["id"]] = len(items)
        all_items.extend(items)
        print(f"   accepted {len(items)} rules")

    print("\n--- pipeline stats ---")
    for k, v in stats.items():
        print(f"  {k:18} {v}")
    print(f"  {'EMITTED':18} {len(all_items)}")
    by_lang: dict = {}
    for it in all_items:
        by_lang[it["lang"]] = by_lang.get(it["lang"], 0) + 1
    print("  by language:", dict(sorted(by_lang.items())))

    if report_only:
        print("\n(report mode — wrote nothing)")
        return 0

    for it in all_items:
        write_rule(it)
    copy_licenses()
    update_attribution(src_counts)
    # regenerate NOTICE
    subprocess.run([sys.executable, os.path.join(REPO, "ingest", "gen_notice.py")], cwd=REPO)
    print(f"\nwrote {len(all_items)} rules + fixtures into rules/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
