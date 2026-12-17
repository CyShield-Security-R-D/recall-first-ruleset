#!/usr/bin/env python3
"""Measure where vygl-rules MISS issues that semgrep-rules can catch.

Oracle: vendor/semgrep-rules (Semgrep Rules License v1.0 — used ONLY as a reference
to discover gaps; its rule bodies are never copied). Each semgrep rule ships a paired
source fixture whose `ruleid:` annotations mark exactly the lines that rule catches —
an exhaustive ground truth of "what semgrep can catch".

Two independent methods, cross-checked:

  (A) EMPIRICAL — run vygl rules over semgrep's own security fixtures and diff against
      the `ruleid:` annotations. A positive annotation is MISSED if no vygl finding lands
      within `--window` lines sharing >=1 CWE (or, for CWE-less oracle rules, line-only).

  (B) STATIC — harvest sink tokens from each oracle rule (incl. metavariable-regex
      alternations) and from vygl rules + the docs/research DKB, then classify each oracle
      rule COVERED / WEAK / GAP by (language, CWE, sink-token) overlap.

  CONFIRMED gap = empirically MISSED AND statically (GAP or WEAK).

Emits benchmark/semgrep_gap_report.{json,md}, ranked by priority.

Run with the pip semgrep (the snap build cannot read the repo mount):
    python benchmark/semgrep_gap.py [--langs python java ...] [--window 3]
    VYGL_SEMGREP=~/sgvenv/bin/semgrep python benchmark/semgrep_gap.py
"""
from __future__ import annotations

import argparse
import collections
import json
import os
import re
import subprocess
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO, "ingest"))
from ingest import CWE_CATEGORY, CWE_TITLES, cwe_ids  # noqa: E402

VENDOR = os.path.join(REPO, "vendor", "semgrep-rules")
RULES = os.path.join(REPO, "rules")
DKB_DIR = os.path.join(REPO, "docs", "research")

# Languages vygl covers (== lint.VALID_LANGS); oracle restricted to these.
VYGL_LANGS = [
    "python", "java", "javascript", "typescript", "go", "csharp", "php",
    "c", "cpp", "ruby", "kotlin", "rust", "scala", "swift", "solidity",
]
LANG_EXTS = {
    "python": (".py",), "java": (".java",), "javascript": (".js",),
    "typescript": (".ts", ".tsx"), "go": (".go",), "csharp": (".cs",),
    "php": (".php",), "c": (".c",), "cpp": (".cpp", ".cc", ".cxx", ".hpp"),
    "ruby": (".rb",), "kotlin": (".kt",), "rust": (".rs",), "scala": (".scala",),
    "swift": (".swift",), "solidity": (".sol",),
}

DEFAULT_SEMGREP = os.path.expanduser(os.environ.get("VYGL_SEMGREP", "~/sgvenv/bin/semgrep"))

# Severity tier per CWE category bucket (drives priority); injection/RCE class first.
TIER = {
    "injection": 3, "deserialization": 3, "ssrf": 3, "path-traversal": 3,
    "xxe": 3, "xss": 3, "dangerous-api": 3, "memory": 3, "format-string": 3,
    "crypto": 2, "authorization": 2, "secrets": 2, "race": 2, "filesystem": 2,
    "info-exposure": 1, "audit": 1,
}

# ruleid/ok-family annotations; comment-token agnostic (#, //, /* */, <!-- -->).
ANNO_RE = re.compile(
    r"(?:#|//|/\*|<!--)\s*(ruleid|ok|todoruleid|todook|deepruleid|proruleid)\s*:\s*(.+)")
POSITIVE = "ruleid"
EXCLUDE = {"todoruleid", "todook", "deepruleid", "proruleid"}  # not OSS-catchable / unfixed

TOKEN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_.]*")
STOP = {
    "def", "return", "if", "else", "elif", "for", "while", "class", "new", "var",
    "let", "const", "public", "private", "protected", "static", "void", "string",
    "int", "func", "fn", "import", "from", "package", "self", "this", "true", "false",
    "null", "none", "nil", "and", "or", "not", "in", "is", "as", "with", "try",
    "except", "catch", "finally", "throw", "throws", "raise", "await", "async",
    "yield", "lambda", "type", "struct", "interface", "enum", "val", "object",
    "module", "the", "args", "kwargs", "name", "value", "key", "obj", "out", "err",
}

PATTERN_STR_KEYS = {
    "pattern", "pattern-not", "pattern-inside", "pattern-not-inside",
    "pattern-regex", "pattern-not-regex", "focus-metavariable",
}


# ---------------------------------------------------------------- token harvest
def _regex_tokens(rx: str) -> set[str]:
    out = set()
    rx = re.sub(r"\(\?[:!=<][^)]*\)", " ", rx)            # drop lookarounds/groups flags
    for part in re.split(r"[|()\\^$\[\]{}?*+.\s,/-]+", rx):
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]{2,}", part or "") and part.lower() not in STOP:
            out.add(part)
    return out


def _pat_tokens(txt: str) -> set[str]:
    txt = re.sub(r"\$\.\.\.[A-Za-z_]*", " ", txt)
    txt = re.sub(r"\$[A-Za-z_][A-Za-z0-9_]*", " ", txt)   # strip metavariables
    txt = txt.replace("...", " ")
    out = set()
    for m in TOKEN_RE.finditer(txt):
        t = m.group(0)
        for cand in {t, t.split(".")[-1]}:
            if len(cand) >= 3 and cand.lower() not in STOP:
                out.add(cand)
    return out


def harvest_sinks(node) -> set[str]:
    """Recursively collect call-name tokens from a rule's detection body."""
    out: set[str] = set()
    if isinstance(node, dict):
        for k, v in node.items():
            if k == "metavariable-regex" and isinstance(v, dict):
                out |= _regex_tokens(str(v.get("regex", "")))
            elif k == "regex" and isinstance(v, str):
                out |= _regex_tokens(v)
            elif k in PATTERN_STR_KEYS and isinstance(v, str):
                out |= _pat_tokens(v)
            else:
                out |= harvest_sinks(v)
    elif isinstance(node, list):
        for v in node:
            out |= harvest_sinks(v)
    elif isinstance(node, str):
        # bare list items under pattern-either etc. ({pattern: ...} handled above;
        # plain strings are rare but tokenize defensively)
        pass
    return out


def _lc(s: set[str]) -> set[str]:
    return {t.lower() for t in s}


# ---------------------------------------------------------------- oracle / DKB
class Oracle:
    __slots__ = ("rule_id", "yaml_path", "fixture", "langs", "cwes", "sinks",
                 "owasp", "message")

    def __init__(self, rule_id, yaml_path, fixture, langs, cwes, sinks, owasp, message):
        self.rule_id, self.yaml_path, self.fixture = rule_id, yaml_path, fixture
        self.langs, self.cwes, self.sinks = langs, cwes, sinks
        self.owasp, self.message = owasp, message


def find_fixture(yaml_path: str, lang: str) -> str | None:
    stem = os.path.splitext(yaml_path)[0]
    for ext in LANG_EXTS.get(lang, ()):
        if os.path.isfile(stem + ext):
            return stem + ext
    return None


def discover_oracle(lang: str) -> list[Oracle]:
    root = os.path.join(VENDOR, lang)
    out: list[Oracle] = []
    if not os.path.isdir(root):
        return out
    for dirpath, _d, files in os.walk(root):
        for fn in sorted(files):
            if not fn.endswith((".yml", ".yaml")) or fn.endswith(".test.yaml"):
                continue
            ypath = os.path.join(dirpath, fn)
            try:
                data = yaml.safe_load(open(ypath, encoding="utf-8", errors="ignore"))
            except yaml.YAMLError:
                continue
            if not isinstance(data, dict) or not isinstance(data.get("rules"), list):
                continue
            for rule in data["rules"]:
                if not isinstance(rule, dict):
                    continue
                meta = rule.get("metadata") if isinstance(rule.get("metadata"), dict) else {}
                if str(meta.get("category", "")).lower() != "security":
                    continue
                rlangs = [str(x).lower() for x in (rule.get("languages") or [])]
                if lang not in rlangs:
                    continue
                fx = find_fixture(ypath, lang)
                owasp = meta.get("owasp")
                owasp = owasp if isinstance(owasp, list) else [owasp] if owasp else []
                out.append(Oracle(
                    rule_id=rule.get("id", ""), yaml_path=ypath, fixture=fx,
                    langs=set(rlangs), cwes=set(cwe_ids(meta)),
                    sinks=harvest_sinks(rule), owasp=owasp,
                    # message intentionally NOT captured: semgrep's rule prose is
                    # license-encumbered. The report uses only facts (id/cwe/path/
                    # harvested tokens) + our own fixture-line references.
                    message=""))
    return out


def parse_dkb(lang: str) -> dict[int, set[str]]:
    """docs/research/<lang>.yaml -> {cwe_int: set(callable tokens)}."""
    path = os.path.join(DKB_DIR, lang + ".yaml")
    out: dict[int, set[str]] = collections.defaultdict(set)
    if not os.path.isfile(path):
        return out
    try:
        data = yaml.safe_load(open(path, encoding="utf-8", errors="ignore"))
    except yaml.YAMLError:
        return out
    for cls in (data or {}).get("classes", []) or []:
        m = re.search(r"(\d+)", str(cls.get("cwe", "")))
        if not m:
            continue
        cwe = int(m.group(1))
        for sink in cls.get("sinks", []) or []:
            head = str(sink).split("#")[0].split("(")[0].strip()
            tok = head.split()[-1] if head.split() else ""
            for cand in {tok, tok.split(".")[-1]}:
                if len(cand) >= 3 and cand.lower() not in STOP and TOKEN_RE.fullmatch(cand or ""):
                    out[cwe].add(cand)
    return out


def build_vygl_index(lang: str) -> tuple[dict[int, set[str]], set[int]]:
    """vygl rules/<lang> -> ({cwe_int: sink tokens}, {cwe_ints with any rule})."""
    idx: dict[int, set[str]] = collections.defaultdict(set)
    cwes: set[int] = set()
    root = os.path.join(RULES, lang)
    for dirpath, _d, files in os.walk(root):
        for fn in sorted(files):
            if not fn.endswith((".yml", ".yaml")):
                continue
            try:
                data = yaml.safe_load(open(os.path.join(dirpath, fn), encoding="utf-8", errors="ignore"))
            except yaml.YAMLError:
                continue
            for rule in (data or {}).get("rules", []) or []:
                if not isinstance(rule, dict):
                    continue
                meta = rule.get("metadata") if isinstance(rule.get("metadata"), dict) else {}
                rc = cwe_ids(meta)
                sinks = harvest_sinks(rule)
                for c in rc:
                    cwes.add(c)
                    idx[c] |= sinks
    # fold DKB intent in
    for c, toks in parse_dkb(lang).items():
        idx[c] |= toks
        cwes.add(c)
    return idx, cwes


# ---------------------------------------------------------------- annotations
def parse_annotations(fixture: str) -> list[tuple[int, str, list[str]]]:
    """-> [(expected_line, kind, [rule_ids])] for ruleid + excluded families."""
    out = []
    try:
        lines = open(fixture, encoding="utf-8", errors="ignore").read().splitlines()
    except OSError:
        return out
    for i, line in enumerate(lines):
        m = ANNO_RE.search(line)
        if not m:
            continue
        kind, payload = m.group(1), m.group(2)
        payload = re.split(r"\*/|-->", payload)[0]
        ids = [x.strip() for x in payload.split(",") if x.strip()]
        out.append((i + 2, kind, ids))   # annotation on line i+1 -> code on i+2 (1-based)
    return out


# ---------------------------------------------------------------- vygl scan
def chunks(seq, n):
    for i in range(0, len(seq), n):
        yield seq[i:i + n]


def finding_cwes_of(r) -> set[int]:
    cw = (r.get("extra", {}).get("metadata", {}) or {}).get("cwe")
    return {int(m.group(1)) for c in (cw if isinstance(cw, list) else [cw] if cw else [])
            for m in [re.search(r"CWE-(\d+)", str(c))] if m}


def run_vygl(lang: str, files: list[str], semgrep: str):
    """-> (findings_by_abspath, error_paths, status)."""
    cfg = os.path.join(RULES, lang)
    by_path: dict[str, list[tuple[int, int, set[int]]]] = collections.defaultdict(list)
    err_paths: set[str] = set()
    if not os.path.isdir(cfg):
        return by_path, err_paths, "no-vygl-rules"
    for batch in chunks(files, 120):
        cmd = [semgrep, "scan", "--json", "--metrics", "off", "--no-git-ignore",
               "--timeout", "30", "--config", cfg, *batch]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
            data = json.loads(p.stdout or "{}")
        except (subprocess.TimeoutExpired, json.JSONDecodeError) as e:
            print(f"   ! scan batch failed ({lang}): {e}", file=sys.stderr)
            continue
        for r in data.get("results", []):
            ap = os.path.abspath(r["path"])
            by_path[ap].append((r["start"]["line"], r.get("end", {}).get("line", r["start"]["line"]),
                                finding_cwes_of(r)))
        for e in data.get("errors", []):
            loc = (e.get("path") or (e.get("spans") or [{}])[0].get("file"))
            if loc:
                err_paths.add(os.path.abspath(loc))
    return by_path, err_paths, None


# ---------------------------------------------------------------- main analysis
def severity_tier(cwes: set[int]) -> int:
    return max((TIER.get(CWE_CATEGORY.get(c, ""), 2) for c in cwes), default=2)


def cwe_label(c: int) -> str:
    t = CWE_TITLES.get(c)
    return f"CWE-{c}: {t}" if t else f"CWE-{c}"


def _match_positive(hits, line, cwes, window, cwe_window) -> str:
    """How a ground-truth positive line is covered by vygl findings.

    Returns 'cwe'  — a finding within `window` lines shares a CWE (or the oracle
                     rule has no CWE), i.e. same issue, same classification;
            'line' — a finding lands on the oracle's exact vulnerable line
                     (span-inclusion, or within `cwe_window`) but tagged a
                     DIFFERENT CWE. vygl still caught the line — it just
                     classifies it more specifically (e.g. cert-validation
                     CWE-295 where Semgrep used CWE-502). Credited as caught.
            ''     — missed.
    """
    line_hit = False
    for sl, el, cw in hits:
        if not (abs(sl - line) <= window or sl <= line <= el):
            continue
        if (not cwes) or (cw & cwes):
            return "cwe"
        if abs(sl - line) <= cwe_window or sl <= line <= el:
            line_hit = True
    return "line" if line_hit else ""


def analyze_lang(lang: str, semgrep: str, window: int, cwe_window: int = 1) -> dict:
    oracle = discover_oracle(lang)
    with_fx = [o for o in oracle if o.fixture]
    vidx, vcwes = build_vygl_index(lang)

    # ---- static classification per oracle rule
    def classify(o: Oracle) -> str:
        has_lang_cwe = any(c in vcwes for c in o.cwes)
        vtok = set()
        for c in o.cwes:
            vtok |= vidx.get(c, set())
        if not o.cwes:
            return "WEAK" if vidx else "GAP"   # cwe-less: best-effort
        if not has_lang_cwe:
            return "GAP"
        return "COVERED" if (_lc(o.sinks) & _lc(vtok)) else "WEAK"

    static = {o.rule_id: classify(o) for o in oracle}

    # ---- empirical: collect in-scope positive ground truth, scan, match
    by_id = {o.rule_id: o for o in with_fx}
    gt = []  # (oracle, fixture_abspath, expected_line)
    fixtures = set()
    for o in with_fx:
        fap = os.path.abspath(o.fixture)
        for line, kind, ids in parse_annotations(o.fixture):
            if kind != POSITIVE:
                continue
            if o.rule_id in ids:
                gt.append((o, fap, line))
                fixtures.add(fap)

    findings, err_paths, status = run_vygl(lang, sorted(fixtures), semgrep) if fixtures else ({}, set(), "no-fixtures")

    missed = collections.defaultdict(lambda: {"count": 0, "examples": []})
    caught = 0
    cwe_agnostic = 0   # caught via same-line match despite a different CWE tag
    skipped_parse = 0
    for o, fap, line in gt:
        if fap in err_paths:
            skipped_parse += 1
            continue
        how = _match_positive(findings.get(fap, []), line, o.cwes, window, cwe_window)
        if how:
            caught += 1
            if how == "line":
                cwe_agnostic += 1
        else:
            key = o.rule_id
            m = missed[key]
            m["count"] += 1
            if len(m["examples"]) < 3:
                m["examples"].append({"fixture": os.path.relpath(fap, REPO), "line": line})

    # ---- assemble rows
    rows = []
    for o in oracle:
        cls = static[o.rule_id]
        miss = missed.get(o.rule_id)
        n_missed = miss["count"] if miss else 0
        empirically_missed = n_missed > 0
        if empirically_missed and cls in ("GAP", "WEAK"):
            bucket = "confirmed"
        elif empirically_missed:
            bucket = "empirical_only"        # vygl has the CWE+sink but missed this construct
        elif cls in ("GAP", "WEAK") and o.fixture:
            bucket = "static_only"
        else:
            continue
        tier = severity_tier(o.cwes)
        rows.append({
            "language": lang,
            "cwe": sorted(o.cwes),
            "cwe_labels": [cwe_label(c) for c in sorted(o.cwes)],
            "semgrep_rule_id": o.rule_id,
            "semgrep_rule_path": os.path.relpath(o.yaml_path, REPO),
            "classification": cls,
            "bucket": bucket,
            "miss_count": n_missed,
            "sink_tokens": sorted(o.sinks)[:25],
            "owasp": o.owasp,
            "message": o.message,
            "examples": (miss or {}).get("examples", []),
            "severity_tier": tier,
            "cwe_unknown": not o.cwes,
        })
    # priority score
    dkb = parse_dkb(lang)
    for r in rows:
        dkb_has = any(c in dkb for c in r["cwe"])
        r["dkb_has_sink"] = dkb_has
        weak = r["classification"] == "WEAK"
        r["priority_score"] = (r["severity_tier"] * 100 + min(r["miss_count"], 10) * 5
                               + (10 if weak else 0) + (5 if dkb_has else 0))
    rows.sort(key=lambda r: (-r["priority_score"], r["language"], -r["miss_count"]))

    return {
        "language": lang,
        "status": status,
        "oracle_rules": len(oracle),
        "oracle_with_fixture": len(with_fx),
        "gt_positives": len(gt),
        "caught": caught,
        "cwe_agnostic": cwe_agnostic,
        "missed": sum(m["count"] for m in missed.values()),
        "parse_skipped": skipped_parse,
        "scan_errors": len(err_paths),
        "confirmed_gaps": sum(1 for r in rows if r["bucket"] == "confirmed"),
        "rows": rows,
    }


def write_reports(per_lang: list[dict], out_dir: str):
    rows = [r for L in per_lang for r in L["rows"]]
    rows.sort(key=lambda r: (-r["priority_score"], r["language"]))
    report = {
        "summary": [{k: L[k] for k in ("language", "status", "oracle_rules",
                                       "oracle_with_fixture", "gt_positives", "caught",
                                       "cwe_agnostic", "missed", "parse_skipped",
                                       "scan_errors", "confirmed_gaps")} for L in per_lang],
        "totals": {
            "confirmed": sum(1 for r in rows if r["bucket"] == "confirmed"),
            "empirical_only": sum(1 for r in rows if r["bucket"] == "empirical_only"),
            "static_only": sum(1 for r in rows if r["bucket"] == "static_only"),
        },
        "rows": rows,
    }
    jpath = os.path.join(out_dir, "semgrep_gap_report.json")
    json.dump(report, open(jpath, "w"), indent=2)

    # markdown
    L = []
    L.append("# vygl ↔ semgrep coverage-gap report\n")
    L.append("Oracle: `vendor/semgrep-rules` (security rules only, vygl-covered languages). "
             "Semgrep is used **only as a reference** to find gaps — its rule bodies are not copied.\n")
    t = report["totals"]
    agn = sum(s["cwe_agnostic"] for s in report["summary"])
    L.append(f"**Confirmed gaps: {t['confirmed']}** · empirical-only: {t['empirical_only']} · "
             f"static-only: {t['static_only']}\n")
    L.append(f"> `caught` credits a vygl finding on the oracle's exact vulnerable line even when vygl "
             f"tags a more specific CWE than Semgrep (the `agn` column counts these — **{agn}** "
             f"positives caught this way). A gap is only counted when vygl flags *nothing* on the line.\n")
    L.append("## Per-language summary\n")
    L.append("| lang | oracle | w/ fixture | gt+ | caught | agn | missed | confirmed | scan_err | parse_skip |")
    L.append("|------|-------:|-----------:|----:|-------:|----:|-------:|----------:|---------:|-----------:|")
    for s in report["summary"]:
        L.append(f"| {s['language']} | {s['oracle_rules']} | {s['oracle_with_fixture']} | "
                 f"{s['gt_positives']} | {s['caught']} | {s['cwe_agnostic']} | {s['missed']} | "
                 f"{s['confirmed_gaps']} | {s['scan_errors']} | {s['parse_skipped']} |")
    for bucket, title in (("confirmed", "Confirmed gaps (missed empirically AND GAP/WEAK statically)"),
                          ("empirical_only", "Empirical-only (vygl has CWE+sink but missed the construct — likely pattern bug)"),
                          ("static_only", "Static-only (no vygl rule for lang+CWE, not reproduced — speculative)")):
        brows = [r for r in rows if r["bucket"] == bucket]
        L.append(f"\n## {title} — {len(brows)}\n")
        for r in brows[:300]:
            ex = r["examples"][0] if r["examples"] else {}
            exs = f" — e.g. `{ex.get('fixture','')}:{ex.get('line','')}`" if ex else ""
            L.append(f"- **[{r['priority_score']}] {r['language']} {('/'.join(r['cwe_labels']) or 'CWE?')}** "
                     f"`{r['semgrep_rule_id']}` ({r['classification']}, missed×{r['miss_count']})"
                     f"{' [dkb]' if r['dkb_has_sink'] else ''}{exs}")
            if r["sink_tokens"]:
                L.append(f"  - sinks: {', '.join(r['sink_tokens'][:12])}")
    mpath = os.path.join(out_dir, "semgrep_gap_report.md")
    open(mpath, "w").write("\n".join(L) + "\n")
    return jpath, mpath


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--langs", nargs="*", default=VYGL_LANGS)
    ap.add_argument("--window", type=int, default=3,
                    help="line tolerance for a CWE-matched finding")
    ap.add_argument("--cwe-window", type=int, default=1,
                    help="tighter tolerance for crediting a same-line finding that carries a "
                         "different CWE than the oracle (0 = exact line / span only)")
    ap.add_argument("--semgrep", default=DEFAULT_SEMGREP)
    ap.add_argument("--out-dir", default=os.path.join(REPO, "benchmark"))
    args = ap.parse_args()

    if "snap" in args.semgrep:
        print(f"WARNING: {args.semgrep} looks like the snap build — it cannot read the "
              f"repo mount and will silently return 0 findings. Use ~/sgvenv/bin/semgrep.",
              file=sys.stderr)
    if not (os.path.isfile(args.semgrep) or os.path.isfile(args.semgrep.split()[0])):
        print(f"WARNING: semgrep not found at {args.semgrep}", file=sys.stderr)

    per_lang = []
    for lang in args.langs:
        print(f"== {lang} ==", flush=True)
        res = analyze_lang(lang, args.semgrep, args.window, args.cwe_window)
        print(f"   oracle={res['oracle_rules']} fixture={res['oracle_with_fixture']} "
              f"gt+={res['gt_positives']} caught={res['caught']} (agn={res['cwe_agnostic']}) "
              f"missed={res['missed']} confirmed={res['confirmed_gaps']} (status={res['status']})", flush=True)
        per_lang.append(res)

    jpath, mpath = write_reports(per_lang, args.out_dir)
    tot = sum(r["confirmed_gaps"] for r in per_lang)
    print(f"\nCONFIRMED GAPS: {tot}")
    print(f"wrote {os.path.relpath(jpath, REPO)} and {os.path.relpath(mpath, REPO)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
