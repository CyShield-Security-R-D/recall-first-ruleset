#!/usr/bin/env python3
"""FROZEN historical scorer (v1) -- kept only to reproduce published numbers.

This is benchmark/score_cve.py exactly as of commit b809f9c, the scorer behind the
n=319 results in ../vygl-research/RECALL-LOOP.md §14 (vygl 121/319 flagged, 67/319
per-rule caught; semgrep-rules 73/319 and 40/319). It has known defects that
inflate or deflate those numbers -- failed scans cached as empty results, absent
fixed files credited as quiet, file-wide fixed-side checks that let an unrelated
same-rule warning cancel a detection, and an mtime-based cache key. Do not use it
for new results; use benchmark/score_cve.py (v2). See docs/EVIDENCE-LEDGER.md.

It reads its own cache (benchmark/corpora/cve/), which v2 never reads or writes.

---- original docstring ----

Score a SAST ruleset against real CVEs in real projects.

Organic real code, real vulnerabilities, ground truth taken from each project's own
fixing commit. Synthetic suites (OWASP Benchmark, Juliet) are constructed shapes and
are kept only as regression guards; this is the corpus that decides whether a change
is worth keeping.

THE PRE-FIX / POST-FIX PAIR IS THE POINT. Every entry pins two commits of the same
repository -- the parent of the fix (vulnerable) and the fix itself. So each entry
yields two measurements:

    recall       does the scanner flag the annotated line at vuln_commit?
    specificity  is it quiet on that file at fix_commit?

A rule that fires on both is matching the SHAPE of the code, not the defect, and its
recall credit is not real. `caught` below requires both; `flagged_vuln` and
`also_flagged_fix` are reported separately so the split is always visible. No
synthetic benchmark can test this property, which is the main reason to prefer this
corpus over one.

Scanning is per annotated FILE, not per repository: the production engine runs
intrafile taint, so the file is exactly what it can see, and scanning whole trees for
a one-line ground truth would cost hours for no extra signal.

    python benchmark/score_cve.py --engine opengrep benchmark/groundtruth/cve/*.yaml
    python benchmark/score_cve.py --compare        # vygl vs semgrep-rules, both sides
"""
from __future__ import annotations

import argparse
import collections
import glob
import json
import os
import subprocess
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(REPO, "rules")
ORACLE = os.path.join(REPO, "vendor", "semgrep-rules")
CVE_ROOT = os.path.join(REPO, "vendor", "cve")

EXT_LANG = {".py": "python", ".php": "php", ".js": "javascript", ".jsx": "javascript",
            ".mjs": "javascript", ".cjs": "javascript", ".ts": "typescript",
            ".tsx": "typescript", ".mts": "typescript",
            ".cts": "typescript", ".java": "java", ".go": "go", ".rb": "ruby",
            ".cs": "csharp", ".c": "c", ".h": "c", ".cpp": "cpp", ".cc": "cpp",
            ".cxx": "cpp", ".hpp": "cpp", ".sol": "solidity",
            # without these four the whole long-tail slice lands in `skipped_missing`
            # and silently vanishes from the denominator
            ".kt": "kotlin", ".kts": "kotlin", ".rs": "rust", ".scala": "scala",
            ".swift": "swift"}

# CWEs that are the same defect under a different label; credit across a family so a
# ruleset is not punished for a defensible taxonomy choice (mirrors score.py's ACCEPT).
FAMILY = {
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
# Memory corruption: rules here commonly tag CWE-120/676/787 where an advisory says
# 121/122. Without a family, a correct detection scores as a miss -- libarchive
# CVE-2025-64031 was exactly that: `insecure-api-strcpy-strcat` fires on the vulnerable
# line (CWE-676/120/787), is silent on the fix, and was still counted as missed.
_MEM = {119, 120, 121, 122, 123, 124, 125, 126, 127, 787, 788, 676, 805}
for _c in _MEM:
    FAMILY.setdefault(_c, set()).update(_MEM)


# Corpus composition target, from 2026 language-usage rankings (Stack Overflow 2025,
# GitHub Octoverse 2025, TIOBE). The corpus is collected to these proportions so it
# mirrors the mix of code actually scanned; WEIGHT re-weights the headline so residual
# imbalance in what could be verifiably collected does not distort it.
WEIGHT = {"javascript": 28, "python": 24, "java": 14, "csharp": 9, "php": 8,
          "go": 7, "cpp": 4, "ruby": 3, "other": 3}
# An unmapped corpus name silently falls into "other" and distorts the weighting, so
# every file added to groundtruth/cve/ must be registered here.
ECO_OF = {}
for _eco, _n in (("javascript", 3), ("python", 3), ("java", 3), ("csharp", 2),
                 ("php", 2), ("go", 2), ("cpp", 2), ("ruby", 2), ("other", 2)):
    ECO_OF[f"cve-{_eco}"] = _eco
    for _i in range(2, _n + 1):
        ECO_OF[f"cve-{_eco}-{_i}"] = _eco


def family(cwe: int) -> set[int]:
    return FAMILY.get(cwe, {cwe})


def lang_of(path: str) -> str | None:
    return EXT_LANG.get(os.path.splitext(path)[1].lower())


CACHE_DIR = os.path.join(REPO, "benchmark", "corpora", "cve")


def ruleset_fingerprint(config_root: str) -> str:
    """Cheap content-identity of a rule tree: (relpath, size, mtime_ns) over its YAMLs.

    This MUST be part of the cache key. Without it the cache hands back pre-change
    findings after a rule edit, so a re-score silently shows no improvement -- which
    is exactly the measurement this harness exists to make.
    """
    import hashlib
    h = hashlib.sha1()
    for dp, dirs, fs in os.walk(config_root):
        dirs.sort()
        for fn in sorted(fs):
            if not fn.endswith((".yml", ".yaml")):
                continue
            fp = os.path.join(dp, fn)
            try:
                st = os.stat(fp)
            except OSError:
                continue
            h.update(os.path.relpath(fp, config_root).encode())
            h.update(str(st.st_size).encode())
            h.update(str(st.st_mtime_ns).encode())
    return h.hexdigest()[:12]


def _cache_path(fp: str, engine: str, path: str) -> str:
    import hashlib
    h = hashlib.sha1(f"{fp}|{engine}|{path}".encode()).hexdigest()[:16]
    return os.path.join(CACHE_DIR, f"{h}.json")


def scan_batch(engine: str, config_root: str, fp: str, lang: str, paths: list[str],
               timeout: int) -> None:
    """One engine invocation for every file of a language, results split per file.

    Scanning file-by-file pays engine startup and rule compilation once PER FILE --
    ~672 invocations for this corpus, about 70 minutes. Batching by language turns
    that into one invocation per (engine, language) and the same work takes minutes.
    """
    paths = [p for p in paths if not os.path.isfile(_cache_path(fp, engine, p))]
    if not paths:
        return
    cfg = os.path.join(config_root, lang)
    if not os.path.isdir(cfg):
        for p in paths:
            json.dump([], open(_cache_path(fp, engine, p), "w"))
        return
    is_og = "opengrep" in os.path.basename(engine)
    cmd = [engine, "scan", "--json", "--no-strict", "--x-ignore-semgrepignore-files",
           "--no-git-ignore", "--timeout", "30", "--jobs", "8", "--config", cfg]
    cmd += ["--taint-intrafile"] if is_og else ["--metrics", "off"]
    by_path: dict[str, list] = {p: [] for p in paths}
    # argv has a length limit and a stray unreadable file should not void the batch
    CHUNK = 120
    for i in range(0, len(paths), CHUNK):
        chunk = paths[i:i + CHUNK]
        try:
            pr = subprocess.run(cmd + chunk, capture_output=True, text=True,
                                timeout=timeout)
            for r in (json.loads(pr.stdout or "{}")).get("results", []) or []:
                rp = r.get("path", "")
                if rp in by_path:
                    by_path[rp].append(r)
                else:  # engine may report an absolute/normalised path
                    for p in chunk:
                        if os.path.abspath(p) == os.path.abspath(rp):
                            by_path[p].append(r)
                            break
        except (subprocess.SubprocessError, json.JSONDecodeError) as e:
            print(f"   ! batch scan failed ({lang}, {len(chunk)} files): {e}",
                  file=sys.stderr)
    os.makedirs(CACHE_DIR, exist_ok=True)
    for p in paths:
        json.dump(by_path[p], open(_cache_path(fp, engine, p), "w"))


def scan_file(engine: str, config_root: str, fp: str, lang: str, path: str,
              cache: dict, timeout: int) -> list[dict]:
    key = (fp, engine, path)
    if key in cache:
        return cache[key]
    disk = _cache_path(fp, engine, path)
    if os.path.isfile(disk):
        try:
            res = json.load(open(disk))
            cache[key] = res
            return res
        except json.JSONDecodeError:
            pass
    scan_batch(engine, config_root, fp, lang, [path], timeout)
    try:
        res = json.load(open(disk))
    except (OSError, json.JSONDecodeError):
        res = []
    cache[key] = res
    return res


def cwes_of(r: dict) -> set[int]:
    md = (r.get("extra") or {}).get("metadata") or {}
    raw = md.get("cwe")
    items = raw if isinstance(raw, list) else [raw] if raw else []
    out = set()
    for it in items:
        import re
        m = re.search(r"(\d+)", str(it))
        if m:
            out.add(int(m.group(1)))
    return out


def is_security(r: dict) -> bool:
    md = (r.get("extra") or {}).get("metadata") or {}
    return str(md.get("category", "")).lower() == "security"


def score(entries: list[dict], engine: str, config_root: str, window: int,
          oracle_side: bool, timeout: int, verbose: bool,
          drop_audit: bool = False) -> dict:
    cache: dict = {}
    fp = ruleset_fingerprint(config_root)
    # prefetch: collect every (lang, file) this run will need and scan them in one
    # invocation per language, instead of paying engine startup once per file
    need: dict[str, set[str]] = collections.defaultdict(set)
    for e in entries:
        for tree, key in (("vuln", "vuln_commit"), ("fix", "fix_commit")):
            root = os.path.join(CVE_ROOT, e["id"], tree)
            for spec in e.get("files", []):
                rel = spec.get("fix_path", spec["path"]) if tree == "fix" else spec["path"]
                lang = lang_of(rel)
                fpath = os.path.join(root, rel)
                if lang and os.path.isfile(fpath):
                    need[lang].add(fpath)
    for lang, paths in sorted(need.items()):
        scan_batch(engine, config_root, fp, lang, sorted(paths), timeout)
    out = {"scored": 0, "caught": 0, "flagged_vuln": 0, "also_flagged_fix": 0,
           "skipped_missing": 0,
           "caught_by_rule": 0,
           "by_class": collections.defaultdict(
               lambda: {"n": 0, "caught": 0, "by_rule": 0}),
           "by_eco": collections.defaultdict(
               lambda: {"n": 0, "caught": 0, "by_rule": 0}),
           "detail": []}
    for e in entries:
        if not e.get("sast_detectable", True):
            continue
        cid = e["id"]
        vroot = os.path.join(CVE_ROOT, cid, "vuln")
        froot = os.path.join(CVE_ROOT, cid, "fix")
        cw = family(int(e["cwe"]))
        hit_vuln = hit_fix = False
        any_file = False
        # per-RULE specificity: which rules actually detected the defect, and do those
        # SAME rules stay quiet once it is fixed? File+CWE granularity lets an unrelated
        # rule of the same family firing after the fix cancel a real catch by another
        # rule -- which is what made the audit-tier ablation read -1.
        caught_by: set[str] = set()
        fix_rules: set[str] = set()
        for spec in e.get("files", []):
            rel = spec["path"]
            lines = set(spec.get("lines") or [])
            vpath = os.path.join(vroot, rel)
            lang = lang_of(rel)
            if not lang or not os.path.isfile(vpath):
                continue
            any_file = True
            res = scan_file(engine, config_root, fp, lang, vpath, cache, timeout)
            if oracle_side:
                res = [r for r in res if is_security(r)]
            if drop_audit:
                res = [r for r in res if not r.get("check_id", "").endswith("-audit")]
            for r in res:
                if not (cwes_of(r) & cw):
                    continue
                if any(abs(int((r.get("start") or {}).get("line", 0)) - ln) <= window
                       for ln in lines):
                    hit_vuln = True
                    caught_by.add(r.get("check_id", ""))
            fpath = os.path.join(froot, spec.get("fix_path", rel))
            if os.path.isfile(fpath):
                fres = scan_file(engine, config_root, fp, lang, fpath, cache, timeout)
                if oracle_side:
                    fres = [r for r in fres if is_security(r)]
                if drop_audit:
                    fres = [r for r in fres
                            if not r.get("check_id", "").endswith("-audit")]
                for r in fres:
                    if cwes_of(r) & cw:
                        hit_fix = True
                        fix_rules.add(r.get("check_id", ""))
        # a rule that fired on the defect and is silent on the fix discriminated it
        discriminating = caught_by - fix_rules
        if not any_file:
            out["skipped_missing"] += 1
            continue
        out["scored"] += 1
        cls = e.get("class", f"CWE-{e['cwe']}")
        eco = ECO_OF.get(str(e.get("_corpus", "")), "other")
        out["by_class"][cls]["n"] += 1
        out["by_eco"][eco]["n"] += 1
        if hit_vuln:
            out["flagged_vuln"] += 1
        if hit_vuln and hit_fix:
            out["also_flagged_fix"] += 1
        if discriminating:
            out["caught_by_rule"] += 1
            out["by_class"][cls]["by_rule"] += 1
            out["by_eco"][eco]["by_rule"] += 1
        if hit_vuln and not hit_fix:
            out["caught"] += 1
            out["by_class"][cls]["caught"] += 1
            out["by_eco"][eco]["caught"] += 1
        if verbose:
            mark = "CAUGHT" if (hit_vuln and not hit_fix) else (
                "shape " if hit_vuln else "MISS  ")
            out["detail"].append(f"  {mark} {cid:<18} CWE-{e['cwe']:<5} {cls}")
        if not discriminating:
            # the improvement worklist: for every CVE we did NOT properly catch,
            # record what the ruleset DID report in that file. The distinction that
            # matters for a fix is "no rule for this class at all" vs "rules fired,
            # just never on the defect" -- those need completely different work.
            near = []
            for spec in e.get("files", []):
                rel = spec["path"]
                vpath = os.path.join(vroot, rel)
                lang = lang_of(rel)
                if not lang or not os.path.isfile(vpath):
                    continue
                for r in scan_file(engine, config_root, fp, lang, vpath, cache, timeout):
                    rid = r.get("check_id", "").split(".")[-1]
                    near.append((int((r.get("start") or {}).get("line", 0)), rid,
                                 bool(cwes_of(r) & cw)))
            out.setdefault("misses", []).append({
                "id": cid, "cwe": int(e["cwe"]), "class": cls,
                "eco": ECO_OF.get(str(e.get("_corpus", "")), "other"),
                "shape_match": bool(hit_vuln and hit_fix),
                "note": str(e.get("sink_note", ""))[:160],
                "where": [(f["path"], f.get("lines")) for f in e.get("files", [])],
                "same_cwe_in_file": sorted({r for _l, r, ok in near if ok}),
                "rules_fired": len(near),
                "distinct_rules": len({r for _l, r, _ok in near}),
            })
    return out


def confusion(entries: list[dict], engine: str, config_root: str, window: int,
              oracle_side: bool, timeout: int, drop_audit: bool = False) -> dict:
    """TP/FP/TN/FN over the paired vulnerable/fixed files.

    The pre-fix/post-fix design makes this a genuine labelled binary task, which a
    one-sided corpus cannot support: each CVE contributes ONE POSITIVE sample (the file
    at the vulnerable commit, where a defect of that CWE provably exists at a known
    line) and ONE NEGATIVE sample (the same file after the maintainer's fix, where that
    defect provably does not).

        TP  right-CWE finding at the annotated region of the vulnerable file
        FN  none there
        FP  right-CWE finding anywhere in the fixed file -- asserting a vulnerability
            that no longer exists
        TN  silent on the fixed file

    Note what this precision is and is not: it measures whether the tool can tell
    vulnerable from fixed for THIS defect class. It is not a general false-positive
    rate, because findings elsewhere in the vulnerable file are unadjudicated, not
    known-false, and are excluded from both columns.
    """
    cache: dict = {}
    fp_id = ruleset_fingerprint(config_root)
    # Same language-batch prefetch score() uses. Without it this path pays engine
    # startup and rule compilation once PER FILE -- measured at ~3 files/minute, which
    # is hours for this corpus. Every scan is written to the on-disk cache as it goes,
    # so the run is interruptible: kill it and re-run, and it resumes from what is
    # already cached rather than starting over.
    need: dict[str, set[str]] = collections.defaultdict(set)
    for e in entries:
        for tree in ("vuln", "fix"):
            root = os.path.join(CVE_ROOT, e["id"], tree)
            for spec in e.get("files", []):
                rel = spec.get("fix_path", spec["path"]) if tree == "fix" else spec["path"]
                lang = lang_of(rel)
                path = os.path.join(root, rel)
                if lang and os.path.isfile(path):
                    need[lang].add(path)
    for lang, paths in sorted(need.items()):
        scan_batch(engine, config_root, fp_id, lang, sorted(paths), timeout)
    tp = fn = fpos = tn = 0
    for e in entries:
        if not e.get("sast_detectable", True):
            continue
        cw = family(int(e["cwe"]))
        vroot = os.path.join(CVE_ROOT, e["id"], "vuln")
        froot = os.path.join(CVE_ROOT, e["id"], "fix")
        hit_v = hit_f = False
        seen = False
        for spec in e.get("files", []):
            rel, lines = spec["path"], set(spec.get("lines") or [])
            lang = lang_of(rel)
            vpath = os.path.join(vroot, rel)
            if not lang or not os.path.isfile(vpath):
                continue
            seen = True
            res = scan_file(engine, config_root, fp_id, lang, vpath, cache, timeout)
            if oracle_side:
                res = [r for r in res if is_security(r)]
            if drop_audit:
                res = [r for r in res if not r.get("check_id", "").endswith("-audit")]
            for r in res:
                if (cwes_of(r) & cw) and any(
                        abs(int((r.get("start") or {}).get("line", 0)) - ln) <= window
                        for ln in lines):
                    hit_v = True
            fpath = os.path.join(froot, spec.get("fix_path", rel))
            if os.path.isfile(fpath):
                fres = scan_file(engine, config_root, fp_id, lang, fpath, cache, timeout)
                if oracle_side:
                    fres = [r for r in fres if is_security(r)]
                if drop_audit:
                    fres = [r for r in fres
                            if not r.get("check_id", "").endswith("-audit")]
                if any(cwes_of(r) & cw for r in fres):
                    hit_f = True
        if not seen:
            continue
        tp += hit_v
        fn += not hit_v
        fpos += hit_f
        tn += not hit_f
    prec = tp / (tp + fpos) if (tp + fpos) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = 2 * prec * rec / (prec + rec) if (prec + rec) else 0.0
    acc = (tp + tn) / max(1, tp + fn + fpos + tn)
    return {"TP": tp, "FN": fn, "FP": fpos, "TN": tn, "precision": prec,
            "recall": rec, "f1": f1, "accuracy": acc,
            "fpr": fpos / max(1, fpos + tn)}


def report_confusion(name: str, c: dict) -> None:
    print(f"\n{name} — paired vulnerable/fixed discrimination")
    print(f"  TP {c['TP']:>4}   FN {c['FN']:>4}   (vulnerable files)")
    print(f"  FP {c['FP']:>4}   TN {c['TN']:>4}   (same files after the fix)")
    print(f"  recall {100 * c['recall']:.1f}%   precision {100 * c['precision']:.1f}%"
          f"   F1 {100 * c['f1']:.1f}%   FPR {100 * c['fpr']:.1f}%"
          f"   accuracy {100 * c['accuracy']:.1f}%")


def load(paths: list[str]) -> list[dict]:
    entries = []
    for p in paths:
        d = yaml.safe_load(open(p, encoding="utf-8")) or {}
        for e in d.get("entries", []) or []:
            e.setdefault("_corpus", d.get("corpus", os.path.basename(p)))
            entries.append(e)
    return entries


def report(name: str, s: dict) -> None:
    n = s["scored"]
    pct = 100.0 * s["caught"] / n if n else 0.0
    pr = 100.0 * s["caught_by_rule"] / n if n else 0.0
    print(f"\n{name}: scored {n}"
          f"\n  caught, per-RULE specificity : {s['caught_by_rule']} ({pr:.0f}%)"
          f"   <- the same rule fired on the bug and not on the fix"
          f"\n  caught, per-FILE specificity : {s['caught']} ({pct:.0f}%)"
          f"   <- stricter: no same-CWE rule may fire after the fix"
          f"\n  alert recall (flagged at vuln): {s['flagged_vuln']} "
          f"({100.0 * s['flagged_vuln'] / n if n else 0:.0f}%)"
          f"\n  also fired after the fix      : {s['also_flagged_fix']}")
    if s["skipped_missing"]:
        print(f"  {s['skipped_missing']} entries skipped (corpus not fetched)")
    print("  by ecosystem:")
    wsum = wtot = 0.0
    for eco, v in sorted(s["by_eco"].items(), key=lambda kv: -WEIGHT.get(kv[0], 0)):
        share = 100.0 * v["n"] / max(1, s["scored"])
        w = WEIGHT.get(eco, 0)
        print(f"    {eco:<12}rule {v['by_rule']:>3}/{v['n']:<4} file {v['caught']:>3}/{v['n']:<4}"
              f" corpus {share:>4.0f}% (target {w}%)")
        if v["n"]:
            wsum += w * v["by_rule"] / v["n"]
            wtot += w
    if wtot:
        print(f"  usage-weighted recall: {100.0 * wsum / wtot:.0f}% "
              f"(covers {wtot}% of the target weight)")
    print("  by class:")
    for cls, v in sorted(s["by_class"].items(), key=lambda kv: -kv[1]["n"]):
        print(f"    {cls:<26}rule {v['by_rule']:>3}/{v['n']:<4} file {v['caught']:>3}/{v['n']}")
    for line in s["detail"]:
        print(line)


def write_worklist(s: dict, path: str) -> None:
    """Group the misses by (ecosystem, class) -- the unit a rule fix operates on."""
    misses = s.get("misses") or []
    groups: dict[tuple[str, str], list[dict]] = collections.defaultdict(list)
    for m in misses:
        groups[(m["eco"], m["class"])].append(m)
    L = ["# CVE miss worklist\n",
         f"{len(misses)} of {s['scored']} scored CVEs not properly caught "
         f"({sum(1 for m in misses if m['shape_match'])} of them shape-matches: the rule "
         f"fired at the vulnerable commit but also after the fix).\n",
         "`same_cwe_in_file` lists vygl rules of the RIGHT CWE family that fired somewhere "
         "in the vulnerable file. Non-empty means the class is covered and the pattern "
         "missed the construct; empty means no rule of that class reached the file at all "
         "— two different kinds of work.\n"]
    for (eco, cls), ms in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        L.append(f"\n## {eco} · {cls} — {len(ms)} missed\n")
        for m in ms:
            tag = "SHAPE-MATCH" if m["shape_match"] else "no detection"
            L.append(f"- **{m['id']}** (CWE-{m['cwe']}, {tag}) — "
                     f"`{m['where'][0][0] if m['where'] else '?'}"
                     f":{m['where'][0][1] if m['where'] else '?'}`")
            if m["note"]:
                L.append(f"  - note: {m['note']}")
            L.append(f"  - vygl fired {m['rules_fired']} finding(s) from "
                     f"{m['distinct_rules']} rule(s) in this file; right-CWE rules present: "
                     f"{', '.join(m['same_cwe_in_file']) or '**none**'}")
    open(path, "w").write("\n".join(L) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("groundtruth", nargs="*",
                    default=sorted(glob.glob(os.path.join(
                        REPO, "benchmark", "groundtruth", "cve", "*.yaml"))))
    ap.add_argument("--window", type=int, default=3)
    ap.add_argument("--vygl-engine", default="opengrep")
    ap.add_argument("--oracle-engine", default="semgrep")
    ap.add_argument("--compare", action="store_true", help="also score semgrep-rules")
    ap.add_argument("--timeout", type=int, default=1800)
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--ablate-audit", action="store_true",
                    help="also score with the -audit companions dropped")
    ap.add_argument("--confusion", action="store_true",
                    help="TP/FP/TN/FN, precision, recall, F1 over the paired files")
    ap.add_argument("--worklist", default=None,
                    help="write a per-miss improvement worklist (markdown) here")
    args = ap.parse_args()

    entries = load(args.groundtruth)
    det = [e for e in entries if e.get("sast_detectable", True)]
    print(f"corpus: {len(entries)} CVEs, {len(det)} marked SAST-detectable "
          f"({len(entries) - len(det)} recorded but out of scope)")

    if args.confusion:
        report_confusion("vygl-rules", confusion(
            det, args.vygl_engine, RULES, args.window, False, args.timeout))
        if args.compare:
            report_confusion("semgrep-rules", confusion(
                det, args.oracle_engine, ORACLE, args.window, True, args.timeout))
        # fall through: --confusion used to return here, so asking for both reports
        # silently gave only the matrix and none of the recall/per-class breakdown

    v = score(det, args.vygl_engine, RULES, args.window, False, args.timeout, args.verbose)
    report("vygl-rules (full)", v)
    if args.ablate_audit:
        t1 = score(det, args.vygl_engine, RULES, args.window, False, args.timeout,
                   False, drop_audit=True)
        report("vygl-rules (tier-1 only, audit companions dropped)", t1)
        print(f"\naudit tier contributes "
              f"{v['caught_by_rule'] - t1['caught_by_rule']:+d} caught (per-rule), "
              f"{v['caught'] - t1['caught']:+d} caught (per-file), "
              f"{v['flagged_vuln'] - t1['flagged_vuln']:+d} flagged-at-vuln")
    if args.worklist:
        write_worklist(v, args.worklist)
        print(f"\nworklist -> {args.worklist}")
    if args.compare:
        o = score(det, args.oracle_engine, ORACLE, args.window, True, args.timeout,
                  args.verbose)
        report("semgrep-rules", o)
        dv = 100.0 * v["caught_by_rule"] / v["scored"] if v["scored"] else 0
        do = 100.0 * o["caught_by_rule"] / o["scored"] if o["scored"] else 0
        print(f"\nDELTA: vygl {dv:.0f}% vs semgrep {do:.0f}%  ({dv - do:+.0f} pt)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
