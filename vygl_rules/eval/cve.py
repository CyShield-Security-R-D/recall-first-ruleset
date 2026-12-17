"""Real-CVE detection scorer, version 2 (M0).

What changed from benchmark/score_cve_v1.py, and why (each was demonstrated):

1. Scan states. A target whose scan failed, timed out, was skipped or is missing
   is ``unresolved``, never a clean negative (vygl_rules/engine.py).
2. Acquisition. An absent fix-side file earns nothing unless its acquisition
   record shows the fix commit deleted it; that outcome is reported as
   ``site_removed``, separately from real discrimination.
3. Patch correspondence. "Still firing after the fix" means the same rule fires
   at the *image* of the annotated site in the fixed file (patchmap.py). A
   same-rule warning elsewhere in the patched file is a distinct, unadjudicated
   finding: it no longer cancels a detection.
4. Unresolved evidence. An ambiguous mapping (a same-rule finding inside a very
   large rewritten hunk, or a rewritten file), a finding at the site whose CWE is
   only a parent/related class, or an incomplete scan produces ``unresolved`` --
   never a manufactured true/false label.
5. Aggregation. One CVE is one case however many files or findings it has; the
   rules are documented in ``decide()`` and in docs/eval/CVE-SCORING.md.
6. Counts. Reports expose total, eligible, resolved and scored counts, list every
   unresolved or excluded case, and keep raw detection recall separate from patch
   discrimination.

The scorer is split into *evidence* (needs the corpus and scan records) and a pure
*decision* over that evidence, so a stored run can be re-decided without files or
an engine (``replay``).
"""
from __future__ import annotations

import collections
import glob
import os
import re
from dataclasses import asdict, dataclass

import yaml

from .. import engine as E
from ..hashing import digest
from . import acquisition
from .patchmap import PatchMap

SCORER_VERSION = "vygl-rules.cve-scorer/2.1"

# CWEs that are the same defect under a different label (carried over unchanged
# from v1 so family semantics are not a hidden variable between the versions).
FAMILY: dict[int, set[int]] = {
    89: {89, 943, 564}, 943: {89, 943}, 78: {78, 77, 88}, 77: {78, 77, 88}, 88: {78, 77, 88},
    79: {79, 80, 116}, 80: {79, 80}, 22: {22, 23, 35, 36, 73, 98}, 23: {22, 23, 36},
    36: {22, 23, 36}, 73: {22, 73, 98}, 98: {22, 73, 98}, 918: {918, 601}, 601: {601, 918},
    502: {502, 915, 94}, 915: {915, 502, 1321}, 1321: {1321, 915}, 94: {94, 95, 502, 913},
    95: {94, 95}, 611: {611, 827}, 327: {327, 328, 326}, 328: {327, 328}, 326: {326, 327},
    798: {798, 259, 321}, 259: {798, 259}, 321: {798, 321}, 90: {90}, 643: {643},
    470: {470, 94, 502, 913}, 913: {913, 470, 94},
    1336: {1336, 94, 74, 79}, 917: {917, 94, 1336},
    134: {134, 787, 125}, 1333: {1333, 400, 730}, 338: {338, 330, 335},
}
_MEM = {119, 120, 121, 122, 123, 124, 125, 126, 127, 787, 788, 676, 805}
for _c in _MEM:
    FAMILY.setdefault(_c, set()).update(_MEM)

# Parent/umbrella classes. A finding at the site tagged only with one of these is
# neither a detection nor a miss for a specific-CWE defect: it is recorded as an
# unresolved CWE relation. New in v2 (v1 silently scored these as misses).
RELATED_PARENTS = {20, 74, 77, 116, 664, 668, 669, 693, 697, 707, 710}

WEIGHT = {"javascript": 28, "python": 24, "java": 14, "csharp": 9, "php": 8,
          "go": 7, "cpp": 4, "ruby": 3, "other": 3}
ECO_OF: dict[str, str] = {}
for _eco, _n in (("javascript", 3), ("python", 3), ("java", 3), ("csharp", 2),
                 ("php", 2), ("go", 2), ("cpp", 2), ("ruby", 2), ("other", 2)):
    ECO_OF[f"cve-{_eco}"] = _eco
    for _i in range(2, _n + 1):
        ECO_OF[f"cve-{_eco}-{_i}"] = _eco


@dataclass(frozen=True)
class ScoreConfig:
    window: int = 3               # lines of slack around an annotated line
    max_span: int = 25            # longer findings localise by their start line only
    large_image: int = 40         # a same-rule hit inside a larger fixed-side image is ambiguous
    min_similarity: float = 0.2   # below this the fixed file is treated as a rewrite
    security_only: bool = False   # keep only metadata.category == security (oracle side)
    drop_audit: bool = False      # drop *-audit companion rules

    def identity(self) -> dict:
        return {"scorer": SCORER_VERSION, "config": asdict(self),
                "family": {str(k): sorted(v) for k, v in sorted(FAMILY.items())},
                "related_parents": sorted(RELATED_PARENTS)}

    def digest(self) -> str:
        return digest(self.identity())[:16]


def family(cwe: int) -> set[int]:
    return FAMILY.get(cwe, {cwe})


def cwes_of(r: dict) -> list[int]:
    md = (r.get("extra") or {}).get("metadata") or {}
    raw = md.get("cwe")
    items = raw if isinstance(raw, list) else [raw] if raw else []
    out = set()
    for it in items:
        m = re.search(r"(\d+)", str(it))
        if m:
            out.add(int(m.group(1)))
    return sorted(out)


def slim(r: dict) -> dict:
    """The fields of an engine finding that scoring uses (kept in run records)."""
    md = (r.get("extra") or {}).get("metadata") or {}
    return {"rule": r.get("check_id", ""),
            "start": int((r.get("start") or {}).get("line", 0)),
            "end": int((r.get("end") or {}).get("line", 0)
                       or (r.get("start") or {}).get("line", 0)),
            "cwes": cwes_of(r),
            "security": str(md.get("category", "")).lower() == "security"}


# ------------------------------------------------------------------ ground truth

def load_groundtruth(paths: list[str]) -> list[dict]:
    entries = []
    for p in paths:
        with open(p, encoding="utf-8") as f:
            d = yaml.safe_load(f) or {}
        for e in d.get("entries", []) or []:
            e = dict(e)
            e["_corpus"] = d.get("corpus", os.path.basename(p))
            e["_file"] = os.path.relpath(p)
            entries.append(e)
    return entries


def default_groundtruth(repo: str) -> list[str]:
    return sorted(glob.glob(os.path.join(repo, "benchmark", "groundtruth", "cve", "*.yaml")))


def groundtruth_issues(entries: list[dict]) -> list[dict]:
    """Structural problems in legacy entries, reported rather than silently fixed."""
    issues = []
    seen = collections.Counter(e["id"] for e in entries)
    for cid, n in seen.items():
        if n > 1:
            issues.append({"id": cid, "issue": f"duplicate entry id ({n} entries)"})
    for e in entries:
        if str(e.get("_corpus")) not in ECO_OF:
            issues.append({"id": e["id"], "issue": f"corpus {e.get('_corpus')!r} unregistered"})
        for f in e.get("files", []) or []:
            if not f.get("lines"):
                issues.append({"id": e["id"], "issue": f"file spec {f.get('path')} has no "
                               "annotated lines (context only; never scored)"})
            if E.lang_of(f.get("path", "")) is None:
                issues.append({"id": e["id"], "issue": f"{f.get('path')}: extension not mapped "
                               "to a scanned language"})
    return issues


# ---------------------------------------------------------------------- evidence

@dataclass
class Side:
    """How to scan one ruleset: engine, per-language config roots, options."""
    name: str
    engine: E.EngineIdentity
    config_root: str
    options: E.ScanOptions
    security_only: bool = False

    def config_for(self, lang: str) -> E.ConfigSet:
        """Every rule directory whose rules the engine would run on a `lang` target.

        Production runs the whole ruleset over a file and the engine filters rules by
        their `languages`. The scorer groups targets by language, so it must hand each
        group every directory holding a rule that applies: rules are not always filed
        under their language's folder (C rules that also declare cpp, TypeScript-folder
        rules that also declare javascript, JavaScript rules that the engine runs on
        TypeScript files, generic/regex rules that apply to every file). Routing by folder
        name dropped those rules for every ruleset (corrected 2026-11-22 for TypeScript,
        generalised 2026-12-07). tests/test_scorer_routing.py and
        benchmark/scorer_parity.py check this.
        """
        want = {lang} | ENGINE_APPLIES.get(lang, set()) | E.ANY_LANGUAGE
        paths = [p for p, langs in _rule_dirs(self.config_root, self.engine) if langs & want]
        return E.ConfigSet.from_paths(paths or [os.path.join(self.config_root, lang)])


# Declared rule languages the engine also runs on a target of another language: opengrep
# 1.25.0 and semgrep 1.173.0 run `javascript` rules on TypeScript files (checked
# 2026-11-22); the reverse does not hold.
ENGINE_APPLIES = {"typescript": {"javascript"}}

_RULE_DIRS: dict[tuple[str, str], list[tuple[str, frozenset]]] = {}


def _loads(engine, path: str) -> bool:
    """semgrep refuses a whole scan when one config file in it is invalid, even with
    --no-strict; opengrep skips the bad rule. So for semgrep a directory that does not
    validate cannot be part of any scan, in production or here."""
    import subprocess
    try:
        r = subprocess.run([engine.path, "--validate", "--metrics", "off", "--disable-version-check",
                            "--config", path], capture_output=True, text=True, timeout=1800)
    except (OSError, subprocess.SubprocessError):
        return False
    return "Configuration is valid" in (r.stdout + r.stderr)


def _rule_dirs(root: str, engine) -> list[tuple[str, frozenset]]:
    """(top-level rule directory, languages its rules declare), cached per root and engine."""
    key = (os.path.abspath(root), getattr(engine, "path", "") or "")
    if key not in _RULE_DIRS:
        out = []
        for name in sorted(os.listdir(root)) if os.path.isdir(root) else []:
            p = os.path.join(root, name)
            if not os.path.isdir(p) or name.startswith("."):
                continue
            langs, _bad = E._config_languages(p)
            if not langs:
                continue
            if engine is not None and not engine.is_opengrep and not _loads(engine, p):
                continue
            out.append((os.path.abspath(p), frozenset(langs)))
        _RULE_DIRS[key] = out
    return _RULE_DIRS[key]


def _tree(cve_root: str, cid: str, tree: str) -> str:
    return os.path.join(cve_root, cid, tree)


def _read(path: str) -> bytes | None:
    try:
        with open(path, "rb") as f:
            return f.read()
    except OSError:
        return None


def scan_corpus(entries: list[dict], side: Side, cve_root: str, cache: E.ScanCache,
                timeout: int = 1800, progress=None) -> dict[str, dict]:
    """One engine invocation per language (chunked); returns records by abs path."""
    need: dict[str, set[str]] = collections.defaultdict(set)
    for e in entries:
        for f in e.get("files", []) or []:
            lang = E.lang_of(f["path"])
            if not lang:
                continue
            need[lang].add(os.path.abspath(os.path.join(_tree(cve_root, e["id"], "vuln"),
                                                        f["path"])))
            need[lang].add(os.path.abspath(os.path.join(
                _tree(cve_root, e["id"], "fix"), f.get("fix_path", f["path"]))))
    records: dict[str, dict] = {}
    for lang, paths in sorted(need.items()):
        existing = [p for p in sorted(paths) if os.path.isfile(p)]
        cfg = side.config_for(lang)
        if not os.path.isdir(cfg.paths[0]):
            # no rules for this language at all: every existing target is unsupported
            cfg = E.ConfigSet(paths=cfg.paths, sha256=digest(["absent", lang]))
        records.update(E.scan(side.engine, cfg, existing, side.options, cache, timeout,
                              progress=progress))
    return records


def _scan_summary(rec: dict | None) -> dict:
    if rec is None:
        return {"status": E.MISSING, "diagnostics": [], "key": None, "unloadable_rules": 0}
    return {"status": rec["status"], "key": rec.get("key"),
            "diagnostics": [{"kind": d["kind"], "message": d["message"][:300]}
                            for d in rec.get("diagnostics", [])],
            "unloadable_rules": sum(len(d.get("rule_ids") or [])
                                    for d in rec.get("config_diagnostics", [])
                                    if d["kind"] in ("rules-unloadable", "rules-skipped")),
            "cache_hit": bool(rec.get("cache_hit"))}


def config_health(records: dict[str, dict]) -> dict:
    """Rules each (config, engine) pair could not load, aggregated over a run."""
    out: dict[str, set] = collections.defaultdict(set)
    for rec in records.values():
        for d in rec.get("config_diagnostics", []) or []:
            if d["kind"] in ("rules-unloadable", "rules-skipped"):
                cfg = ",".join(rec["config"]["paths"])
                out[cfg].update(d.get("rule_ids") or [])
    return {k: sorted(v) for k, v in sorted(out.items())}


def _unmapped(path: str) -> dict:
    return {"status": E.UNSUPPORTED, "key": None, "findings": [],
            "diagnostics": [{"kind": "no-language", "message":
                             f"extension {os.path.splitext(path)[1]!r} maps to no scanned language"}]}


def collect_evidence(entries: list[dict], records: dict[str, dict], cve_root: str) -> list[dict]:
    """Per-case evidence: acquisition state, scan status, findings, site mapping."""
    cases = []
    for e in entries:
        cid = e["id"]
        vroot, froot = _tree(cve_root, cid, "vuln"), _tree(cve_root, cid, "fix")
        vrec, frec = acquisition.load_record(vroot), acquisition.load_record(froot)
        sites = []
        for f in e.get("files", []) or []:
            rel = f["path"]
            frel = f.get("fix_path", rel)
            lines = sorted({int(x) for x in (f.get("lines") or [])})
            vpath = os.path.abspath(os.path.join(vroot, rel))
            fpath = os.path.abspath(os.path.join(froot, frel))
            vbytes, fbytes = _read(vpath), _read(fpath)
            vstate, vdetail = acquisition.path_state(vrec, rel, vbytes)
            fstate, fdetail = acquisition.path_state(frec, frel, fbytes)
            vscan, fscan = records.get(vpath), records.get(fpath)
            if E.lang_of(rel) is None:
                # an extension no scanner language covers (e.g. .cshtml) is a coverage
                # gap: unsupported, counted as not detected -- not a missing file
                vscan = _unmapped(vpath) if vbytes is not None else None
                fscan = _unmapped(fpath) if fbytes is not None else None
            site = {
                "path": rel, "fix_path": frel, "lines": lines, "lang": E.lang_of(rel),
                "vuln": {"acquisition": vstate, "acquisition_detail": vdetail,
                         "scan": _scan_summary(vscan if vbytes is not None else None),
                         "findings": [slim(r) for r in (vscan or {}).get("findings", [])]},
                "fix": {"acquisition": fstate, "acquisition_detail": fdetail,
                        "scan": _scan_summary(fscan if fbytes is not None else None),
                        "findings": [slim(r) for r in (fscan or {}).get("findings", [])],
                        "image": None, "similarity": None},
            }
            if lines and vbytes is not None and fbytes is not None:
                pm = PatchMap(vbytes.decode("utf-8", "replace"),
                              fbytes.decode("utf-8", "replace"))
                site["fix"]["image"] = pm.image(min(lines), max(lines)).as_dict()
                site["fix"]["similarity"] = round(pm.similarity, 4)
            sites.append(site)
        cases.append({
            "id": cid, "corpus": e.get("_corpus"), "eco": ECO_OF.get(str(e.get("_corpus")),
                                                                     "other"),
            "cwe": int(e["cwe"]), "class": e.get("class", f"CWE-{e['cwe']}"),
            "eligible": bool(e.get("sast_detectable", True)),
            "reason_if_not": e.get("reason_if_not", ""),
            "vuln_commit": e.get("vuln_commit"), "fix_commit": e.get("fix_commit"),
            "repo": e.get("repo"), "sites": sites,
        })
    return cases


# ---------------------------------------------------------------------- decision

def _keep(fs: list[dict], cfg: ScoreConfig) -> list[dict]:
    out = fs
    if cfg.security_only:
        out = [x for x in out if x.get("security")]
    if cfg.drop_audit:
        out = [x for x in out if not x["rule"].endswith("-audit")]
    return out


def _near(x: dict, lo: int, hi: int, cfg: ScoreConfig) -> bool:
    """Does finding x touch lines [lo, hi] within the window?"""
    s, e = x["start"], max(x["end"], x["start"])
    if e - s + 1 > cfg.max_span:
        e = s  # a region-sized match does not localise the defect
    return s - cfg.window <= hi and lo <= e + cfg.window


def _at_lines(x: dict, lines: list[int], cfg: ScoreConfig) -> bool:
    return any(_near(x, ln, ln, cfg) for ln in lines)


COMPLETE = (E.OK,)


def decide_site(site: dict, fam: set[int], cfg: ScoreConfig) -> dict:
    """Outcome for one annotated site. Pure function of the evidence record."""
    out = {"path": site["path"], "detection": None, "detection_reason": "",
           "detected_by": [], "discrimination": "not_applicable",
           "discrimination_reason": "", "discriminating_rules": [], "persisted_rules": [],
           "site_negative": None, "site_negative_reason": "",
           "fix_same_rule_elsewhere": 0, "fix_same_family_elsewhere": 0}
    lines = site["lines"]
    v, fx = site["vuln"], site["fix"]
    if not lines:
        out["detection"] = "context_only"
        return out

    # ---------------------------------------------------------- detection
    vstatus = v["scan"]["status"]
    vfind = _keep(v["findings"], cfg)
    exact = [x for x in vfind if set(x["cwes"]) & fam and _at_lines(x, lines, cfg)]
    related = [x for x in vfind if not (set(x["cwes"]) & fam)
               and set(x["cwes"]) & RELATED_PARENTS and _at_lines(x, lines, cfg)]
    acq_ok = v["acquisition"] in ("verified-present", "unverified-present")
    if not acq_ok:
        out["detection"], out["detection_reason"] = "unresolved", (
            f"vulnerable file not acquired ({v['acquisition']})")
    elif exact:
        out["detection"] = "detected"
        out["detected_by"] = sorted({x["rule"] for x in exact})
        out["detection_reason"] = "right-family finding at the annotated lines"
    elif vstatus == E.UNSUPPORTED:
        out["detection"], out["detection_reason"] = "not_detected", "unsupported: no rules"
    elif vstatus not in COMPLETE:
        out["detection"], out["detection_reason"] = "unresolved", f"vulnerable scan {vstatus}"
    elif related:
        out["detection"], out["detection_reason"] = "unresolved", (
            "only parent/related-CWE findings at the site: "
            + ", ".join(sorted({f"{x['rule']}{x['cwes']}" for x in related}))[:300])
    else:
        out["detection"], out["detection_reason"] = "not_detected", "no right-family finding"

    # ----------------------------------------- negative sample: the fixed site
    fstatus = fx["scan"]["status"]
    ffind = _keep(fx["findings"], cfg)
    image = fx.get("image")
    fam_hits_fix = [x for x in ffind if set(x["cwes"]) & fam]
    if fx["acquisition"] == "deleted":
        out["site_negative"], out["site_negative_reason"] = "site_removed", (
            "fixed file deleted by the fix commit")
    elif fx["acquisition"] not in ("verified-present", "unverified-present"):
        out["site_negative"], out["site_negative_reason"] = "unresolved", (
            f"fixed file not acquired ({fx['acquisition']}: {fx.get('acquisition_detail')})")
    elif image is None:
        out["site_negative"], out["site_negative_reason"] = "unresolved", "no site mapping"
    else:
        lo, hi = image["start"], max(image["end"], image["start"] - 1)
        at_site = [x for x in fam_hits_fix if _near(x, lo, max(hi, lo), cfg)]
        out["fix_same_family_elsewhere"] = len(fam_hits_fix) - len(at_site)
        if at_site:
            out["site_negative"] = "flagged"
            out["site_negative_reason"] = "right-family finding at the fixed site: " + ", ".join(
                sorted({x["rule"] for x in at_site}))
        elif fstatus not in COMPLETE:
            out["site_negative"], out["site_negative_reason"] = "unresolved", (
                f"fixed scan {fstatus}")
        else:
            out["site_negative"], out["site_negative_reason"] = "clean", (
                "no right-family finding at the fixed site")

    # ------------------------------------------------------- discrimination
    if out["detection"] != "detected":
        return out
    if out["site_negative"] == "site_removed":
        out["discrimination"] = "site_removed"
        out["discrimination_reason"] = "the fix deleted the file; no negative sample"
        return out
    if fx["acquisition"] not in ("verified-present", "unverified-present") or image is None:
        out["discrimination"] = "unresolved"
        out["discrimination_reason"] = out["site_negative_reason"]
        return out
    lo, hi = image["start"], max(image["end"], image["start"])
    large = image["size"] > cfg.large_image
    rewrite = fx.get("similarity") is not None and fx["similarity"] < cfg.min_similarity
    per_rule = {}
    for rule in out["detected_by"]:
        same = [x for x in ffind if x["rule"] == rule]
        inside = [x for x in same if _near(x, lo, hi, cfg)]
        elsewhere = len(same) - len(inside)
        out["fix_same_rule_elsewhere"] += elsewhere
        if inside:
            per_rule[rule] = ("unresolved", "same rule inside a large rewritten region") if (
                large or rewrite) else ("persisted", "same rule fires at the fixed site")
        elif fstatus not in COMPLETE:
            per_rule[rule] = ("unresolved", f"fixed scan {fstatus}")
        elif same and rewrite:
            per_rule[rule] = ("unresolved", "fixed file rewritten; same rule fires elsewhere")
        else:
            per_rule[rule] = ("discriminated", "silent at the fixed site" + (
                f" ({elsewhere} distinct same-rule finding(s) elsewhere)" if elsewhere else ""))
    states = {s for s, _ in per_rule.values()}
    out["discriminating_rules"] = sorted(r for r, (s, _) in per_rule.items()
                                         if s == "discriminated")
    out["persisted_rules"] = sorted(r for r, (s, _) in per_rule.items() if s == "persisted")
    for state in ("discriminated", "unresolved", "persisted"):
        if state in states:
            out["discrimination"] = state
            out["discrimination_reason"] = "; ".join(
                f"{r}: {why}" for r, (s, why) in sorted(per_rule.items()) if s == state)[:500]
            break
    return out


def decide(case: dict, cfg: ScoreConfig) -> dict:
    """Aggregate site outcomes into one outcome per CVE.

    Aggregation rules (one CVE = one case):
      detection       detected if any site is detected; else unresolved if any site
                      is unresolved; else not_detected. Context-only sites are ignored.
      discrimination  among detected sites: discriminated if any; else unresolved if
                      any; else persisted if any; else site_removed.
      site_negative   flagged if any mapped fixed site is flagged; else unresolved if
                      any; else clean if any; else site_removed.
    Duplicate findings (same rule, several lines) never count twice: outcomes are
    per site and per rule, not per finding.
    """
    fam = family(case["cwe"])
    sites = [decide_site(s, fam, cfg) for s in case["sites"]]
    scored = [s for s in sites if s["detection"] != "context_only"]

    def pick(key: str, order: tuple[str, ...], default: str) -> str:
        vals = {s[key] for s in scored if s[key]}
        for o in order:
            if o in vals:
                return o
        return default

    detection = pick("detection", ("detected", "unresolved", "not_detected"), "unresolved")
    det_sites = [s for s in scored if s["detection"] == "detected"]
    if detection == "detected":
        vals = {s["discrimination"] for s in det_sites}
        discrimination = next(o for o in ("discriminated", "unresolved", "persisted",
                                          "site_removed", "not_applicable") if o in vals or
                              o == "not_applicable")
    else:
        discrimination = "not_applicable"
    site_negative = pick("site_negative", ("flagged", "unresolved", "clean", "site_removed"),
                         "unresolved")
    reasons = [f"{s['path']}: {s['detection_reason']}" for s in scored]
    if not scored:
        reasons = ["no annotated site with lines"]
    return {
        "id": case["id"], "eligible": case["eligible"], "eco": case["eco"],
        "class": case["class"], "cwe": case["cwe"],
        "detection": detection, "detection_reasons": reasons,
        "detected_by": sorted({r for s in det_sites for r in s["detected_by"]}),
        "discrimination": discrimination,
        "discrimination_reasons": [f"{s['path']}: {s['discrimination_reason']}"
                                   for s in det_sites],
        "site_negative": site_negative,
        "site_negative_reasons": [f"{s['path']}: {s['site_negative_reason']}"
                                  for s in scored],
        "fix_same_rule_elsewhere": sum(s["fix_same_rule_elsewhere"] for s in scored),
        "fix_same_family_elsewhere": sum(s["fix_same_family_elsewhere"] for s in scored),
        "sites": sites,
    }


# ----------------------------------------------------------------------- summary

def summarize(cases: list[dict], outcomes: list[dict]) -> dict:
    total = len(cases)
    elig = [o for o in outcomes if o["eligible"]]
    det = collections.Counter(o["detection"] for o in elig)
    disc = collections.Counter(o["discrimination"] for o in elig if o["detection"] == "detected")
    neg = collections.Counter(o["site_negative"] for o in elig)
    tp, fn = det["detected"], det["not_detected"]
    fp, tn = neg["flagged"], neg["clean"]
    prec = tp / (tp + fp) if tp + fp else None
    rec = tp / (tp + fn) if tp + fn else None
    f1 = 2 * prec * rec / (prec + rec) if prec and rec else None
    by = {}
    for dim in ("eco", "class"):
        agg: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        for o in elig:
            c = agg[o[dim]]
            c["n"] += 1
            c[o["detection"]] += 1
            if o["detection"] == "detected":
                c["disc_" + o["discrimination"]] += 1
        by[dim] = {k: dict(v) for k, v in sorted(agg.items())}
    n = len(elig)
    wsum = wtot = 0.0
    for eco, v in by["eco"].items():
        w = WEIGHT.get(eco, 0)
        if v.get("n"):
            wsum += w * v.get("disc_discriminated", 0) / v["n"]
            wtot += w
    return {
        "counts": {"total": total, "eligible": n, "out_of_scope": total - n,
                   "detection_resolved": det["detected"] + det["not_detected"],
                   "detection_unresolved": det["unresolved"],
                   "discrimination_resolved": disc["discriminated"] + disc["persisted"],
                   "discrimination_unresolved": disc["unresolved"],
                   "site_removed": disc["site_removed"]},
        "detection": dict(det), "discrimination": dict(disc), "site_negative": dict(neg),
        "rates": {
            # denominators are ALL eligible cases: unresolved is never credited
            "detection_recall": det["detected"] / n if n else None,
            "discrimination_recall": disc["discriminated"] / n if n else None,
            "legacy_comparable_caught": (disc["discriminated"] + disc["site_removed"]) / n
            if n else None,
            "usage_weighted_discrimination": wsum / wtot if wtot else None,
        },
        "confusion_site_level": {
            "TP": tp, "FN": fn, "positives_unresolved": det["unresolved"],
            "FP": fp, "TN": tn, "negatives_unresolved": neg["unresolved"],
            "negatives_removed": neg["site_removed"],
            "precision": prec, "recall": rec, "f1": f1,
            "note": "FP/TN are judged at the image of the annotated site in the fixed "
                    "file; right-family findings elsewhere in the fixed file are "
                    "unadjudicated and reported as fix_same_family_elsewhere",
            "fix_same_family_elsewhere_cases": sum(1 for o in elig
                                                   if o["fix_same_family_elsewhere"]),
        },
        "by": by,
    }


def unresolved_listing(outcomes: list[dict]) -> list[dict]:
    rows = []
    for o in outcomes:
        if not o["eligible"]:
            continue
        if o["detection"] == "unresolved":
            rows.append({"id": o["id"], "what": "detection",
                         "why": "; ".join(o["detection_reasons"])[:400]})
        if o["discrimination"] == "unresolved":
            rows.append({"id": o["id"], "what": "discrimination",
                         "why": "; ".join(o["discrimination_reasons"])[:400]})
        if o["discrimination"] == "site_removed":
            rows.append({"id": o["id"], "what": "discrimination (site removed)",
                         "why": "; ".join(o["discrimination_reasons"])[:400]})
    return rows


def incomplete_required(cases: list[dict]) -> list[dict]:
    """Eligible sites whose required scans/acquisitions are incomplete (strict mode)."""
    rows = []
    for c in cases:
        if not c["eligible"]:
            continue
        for s in c["sites"]:
            if not s["lines"]:
                continue
            for side in ("vuln", "fix"):
                st = s[side]
                acq = st["acquisition"]
                if side == "fix" and acq == "deleted":
                    continue
                if acq not in ("verified-present",):
                    rows.append({"id": c["id"], "path": s["path"], "side": side,
                                 "problem": f"acquisition {acq}"})
                elif st["scan"]["status"] not in (E.OK, E.UNSUPPORTED):
                    rows.append({"id": c["id"], "path": s["path"], "side": side,
                                 "problem": f"scan {st['scan']['status']}: " + "; ".join(
                                     d["kind"] for d in st["scan"]["diagnostics"])})
                elif st["scan"].get("unloadable_rules"):
                    rows.append({"id": c["id"], "path": s["path"], "side": side,
                                 "problem": f"{st['scan']['unloadable_rules']} rule(s) of the "
                                            "declared config did not load on this engine"})
    return rows
