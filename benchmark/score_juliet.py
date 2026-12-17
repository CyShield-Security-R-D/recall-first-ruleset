#!/usr/bin/env python3
"""Score vygl-rules (vs Semgrep) on the NIST Juliet Test Suite — line-level ground truth.

Juliet (NSA CAS, distributed by NIST SARD) ships `manifest.xml`, which names every
flawed file and the exact line of every flaw:

    <container><testcase>
      <file path="CWE89_SQL_Injection__connect_tcp_execute_01.java">
        <flaw line="58"  name="CWE-089: Improper Neutralization ... ('SQL Injection')"/>
        <flaw line="115" name="CWE-089: Improper Neutralization ... ('SQL Injection')"/>
      </file>
      <file path="CWE89_SQL_Injection__connect_tcp_execute_81b.java"/>   <!-- no flaw -->
    </testcase></container>

`path` is a BASENAME (no directory); Juliet basenames are unique modulo 3 harness
files, so findings are matched to ground truth by basename. Flaw `line`s are the
`/* POTENTIAL FLAW: */`-annotated lines, which for taint-style CWEs means a
testcase carries TWO flaw entries — the tainted *source* and the *sink*. A SAST
tool reports one finding, at the sink, so scoring raw flaw lines caps a perfect
tool near 50%. The unit of recall is therefore the (file, CWE) pair — every
flawed Juliet file has exactly one CWE and 1-4 flaw lines — and a unit is
recalled when any finding lands within +/-WINDOW lines of any of its flaw lines.
Applied identically to every ruleset, so the comparison stays fair.

Precision uses Juliet's naming convention as the negative set: `good*()` methods
(and `*_good*.java` files) are the fixed variants of the same sink and must NOT
fire. Findings inside a good region are false positives.

Modes:

  # per-CWE recall for one findings file
  python benchmark/score_juliet.py recall <findings.json> [--files slice.txt]

  # head-to-head: per-CWE recall for both + the FN clusters (semgrep hits, vygl misses)
  python benchmark/score_juliet.py compare <vygl.json> <semgrep.json> [--files slice.txt]

Options: --manifest PATH (default vendor/juliet/java/manifest.xml), --root PATH
(default vendor/juliet/java/src/testcases), --window N (default 3), --files PATH
(newline-delimited list of the files actually scanned; restricts the ground-truth
denominator to that slice — REQUIRED for a bounded subset to be meaningful),
--cwe-match family|exact|any (default family), --all-categories (default: count
only findings whose metadata.category == "security"), --examples N (default 3).
"""
from __future__ import annotations
import argparse, collections, os, re, sys
import xml.etree.ElementTree as ET

MANIFEST = "vendor/juliet/java/manifest.xml"
ROOT = "vendor/juliet/java/src/testcases"

# CWE families — a finding counts for a flaw when both sit in the same family
# (or are equal). Mirrors score.py's ACCEPT: rulesets legitimately label the same
# bug with a neighbouring CWE, and penalising that measures taxonomy, not recall.
FAMILIES = [
    {89, 564, 943},                       # SQL / ORM / NoSQL injection
    {78, 77, 88},                         # OS command injection
    {22, 23, 35, 36, 73},                 # path traversal
    {79, 80, 81, 82, 83, 84, 85, 86, 87, 116},  # XSS
    {90},                                 # LDAP injection
    {91, 643},                            # XPath / XML injection
    {93, 113, 117},                       # CRLF / log injection / response splitting
    {94, 95, 470, 914},                   # code injection / reflection
    {326, 327, 328, 329, 780},            # weak crypto
    {330, 336, 338},                      # weak randomness
    {259, 321, 798},                      # hardcoded credentials
    {312, 319, 315, 359},                 # cleartext / sensitive exposure
    {190, 191, 197, 681},                 # integer overflow / truncation
    {129, 125, 787, 789},                 # bounds / index / alloc size
    {209, 497, 532, 534, 535},            # information leak
    {614, 1004},                          # cookie flags
    {382, 383},                           # J2EE bad practice
    {476, 690},                           # null deref
    {395, 396, 397},                      # overbroad catch
    {563, 561, 570, 571},                 # dead / useless code
    {369, 189},                           # divide by zero
]
FAMILY = {c: i for i, fam in enumerate(FAMILIES) for c in fam}

_CWE_RE = re.compile(r"CWE-0*(\d+)")
# Juliet good/bad method declarations, brace-matched below.
_DECL_RE = re.compile(r"\b(bad|good)(\w*)\s*\([^;{)]*\)\s*(?:throws [\w.,\s]+?)?\{")


def _cwe_ok(flaw_cwe, found_cwes, mode):
    if mode == "any":
        return True
    if flaw_cwe in found_cwes:
        return True
    if mode == "exact":
        return False
    fam = FAMILY.get(flaw_cwe)
    return fam is not None and any(FAMILY.get(c) == fam for c in found_cwes)


def load_manifest(path=MANIFEST):
    """manifest.xml -> {basename: (cwe, [flaw lines])}. Tolerates the two stray
    duplicate </testcase> tags shipped in the Juliet 1.3 Java manifest."""
    raw = open(path, encoding="utf-8", errors="replace").read()
    raw = re.sub(r"(</testcase>\s*)\n(\s*</testcase>\s*\n)", r"\1\n", raw)
    gt = {}
    for case in ET.fromstring(raw):
        for f in case:
            lines, cwe = [], None
            for flaw in f:
                m = _CWE_RE.match(flaw.get("name", ""))
                if m and flaw.get("line"):
                    cwe = int(m.group(1))
                    lines.append(int(flaw.get("line")))
            if lines:
                gt[f.get("path")] = (cwe, sorted(lines))
    return gt


def load_findings(path, security_only=True):
    """semgrep/opengrep --json -> [(basename, line, {cwes}, rule_id)]."""
    import json
    out = []
    for r in json.load(open(path))["results"]:
        meta = (r.get("extra", {}).get("metadata", {}) or {})
        if security_only and meta.get("category") != "security":
            continue
        cw = meta.get("cwe")
        cwes = {int(m.group(1)) for c in (cw if isinstance(cw, list) else [cw] if cw else [])
                for m in [_CWE_RE.search(str(c))] if m}
        out.append((os.path.basename(r["path"]), r["start"]["line"], cwes, r.get("check_id", "")))
    return out


def _blank_noncode(src):
    """Blank out comments and string/char literals (newlines preserved) so brace
    matching and declaration scanning can't be fooled by them."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == "/" and i + 1 < n and src[i + 1] in "/*":
            end = src.find("\n", i) if src[i + 1] == "/" else src.find("*/", i + 2) + 2
            end = n if end <= 1 else end
            out.append(re.sub(r"[^\n]", " ", src[i:end])); i = end
        elif c in "\"'":
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == "\\" else 1
            out.append(" " * (min(j, n - 1) - i + 1)); i = min(j, n - 1) + 1
        else:
            out.append(c); i += 1
    return "".join(out)


def good_regions(path):
    """[(start_line, end_line)] of every `good*` method in a Juliet source file.
    Whole file when the basename marks it a good variant."""
    base = os.path.basename(path)
    if "_good" in base or "goodG2B" in base or "goodB2G" in base:
        return [(1, 10 ** 9)]
    try:
        src = _blank_noncode(open(path, encoding="utf-8", errors="replace").read())
    except OSError:
        return []
    regions = []
    for m in _DECL_RE.finditer(src):
        if m.group(1) != "good":
            continue
        depth, i = 0, m.end() - 1
        while i < len(src):
            if src[i] == "{":
                depth += 1
            elif src[i] == "}":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        regions.append((src.count("\n", 0, m.start()) + 1, src.count("\n", 0, i) + 1))
    return regions


def index_corpus(root=ROOT):
    """{basename: path} for the corpus, skipping the antbuild/ duplicates."""
    idx = {}
    for dirpath, dirnames, filenames in os.walk(root):
        if "antbuild" in dirpath:
            continue
        dirnames[:] = [d for d in dirnames if d != "antbuild"]
        for fn in filenames:
            if fn.endswith(".java"):
                idx.setdefault(fn, os.path.join(dirpath, fn))
    return idx


def restrict(gt, files_list):
    """Cut the ground truth down to the files actually scanned."""
    if not files_list:
        return gt
    scanned = {os.path.basename(l.strip()) for l in open(files_list) if l.strip()}
    return {k: v for k, v in gt.items() if k in scanned}


def score(gt, findings, window, mode):
    """-> (hits, by_cwe Counter of hits, detail {basename: bool})."""
    by_file = collections.defaultdict(list)
    for base, line, cwes, rule in findings:
        by_file[base].append((line, cwes, rule))
    hit_cwe, detail = collections.Counter(), {}
    for base, (cwe, lines) in gt.items():
        ok = any(any(abs(line - fl) <= window for fl in lines) and _cwe_ok(cwe, cwes, mode)
                 for line, cwes, _ in by_file.get(base, ()))
        detail[base] = ok
        if ok:
            hit_cwe[cwe] += 1
    return sum(hit_cwe.values()), hit_cwe, detail


_BASE_CWE_RE = re.compile(r"^CWE(\d+)_")
_VARIANT_RE = re.compile(r"_(\d{2})([a-z]?)(?:_(bad|base|good\w*))?\.java$")


def _variant(base):
    m = _VARIANT_RE.search(base)
    return m.group(1) if m else None


def _multifile(base):
    """True when this testcase splits source and sink across files (`_51a`, `_81_bad`)."""
    m = _VARIANT_RE.search(base)
    return bool(m) and bool(m.group(2) or m.group(3))


def precision(gt, findings, window, mode, idx):
    """FP = finding inside a `good*` region **for the CWE that testcase is about**.

    The CWE scoping matters: Juliet's `good()` methods fix only the weakness the
    testcase targets, so a cookie-flag (CWE-614) finding inside a CWE-113
    response-splitting `good()` method is a real finding of a different bug, not
    a false positive. Counting it as one would punish breadth."""
    cache, fp, tp = {}, 0, 0
    for base, line, cwes, _rule in findings:
        path = idx.get(base)
        if path is None:
            continue
        m = _BASE_CWE_RE.match(base)
        tc_cwe = int(m.group(1)) if m else None
        if base not in cache:
            cache[base] = good_regions(path)
        if any(s <= line <= e for s, e in cache[base]):
            if tc_cwe is not None and _cwe_ok(tc_cwe, cwes, mode):
                fp += 1
            continue
        g = gt.get(base)
        if g and any(abs(line - fl) <= window for fl in g[1]) and _cwe_ok(g[0], cwes, mode):
            tp += 1
    return tp, fp


def _table(gt, rows, names):
    """rows: list of per-CWE hit Counters, one per ruleset."""
    tot = collections.Counter(cwe for cwe, _ in gt.values())
    hdr = f"{'CWE':>7}{'flaws':>8}" + "".join(f"{n:>12}" for n in names)
    print(hdr); print("-" * len(hdr))
    for cwe, n in tot.most_common():
        cells = "".join(f"{r[cwe]:>5} {r[cwe]/n*100:>4.0f}%" for r in rows)
        print(f"{'CWE-'+str(cwe):>7}{n:>8}{cells}")
    print("-" * len(hdr))
    tn = sum(tot.values())
    cells = "".join(f"{sum(r.values()):>5} {sum(r.values())/tn*100:>4.0f}%" for r in rows)
    print(f"{'TOTAL':>7}{tn:>8}{cells}")


def cmd_recall(args):
    gt = restrict(load_manifest(args.manifest), args.files)
    f = load_findings(args.findings, not args.all_categories)
    n, by, _ = score(gt, f, args.window, args.cwe_match)
    _table(gt, [by], ["recall"])
    idx = index_corpus(args.root)
    tp, fp = precision(gt, f, args.window, args.cwe_match, idx)
    print(f"\nfindings={len(f)}  units={len(gt)}  recalled={n}")
    print(f"precision proxy: TP(at flaw)={tp}  FP(in good* region)={fp}"
          f"  -> {tp/(tp+fp)*100 if tp+fp else 0:.0f}%")


def cmd_compare(args):
    gt = restrict(load_manifest(args.manifest), args.files)
    idx = index_corpus(args.root)
    fv = load_findings(args.vygl, not args.all_categories)
    fs = load_findings(args.semgrep, not args.all_categories)
    nv, byv, dv = score(gt, fv, args.window, args.cwe_match)
    ns, bys, ds = score(gt, fs, args.window, args.cwe_match)
    _table(gt, [byv, bys], ["vygl", "semgrep"])
    print(f"\nvygl findings={len(fv)}  semgrep findings={len(fs)}  units={len(gt)}")
    for name, f in (("vygl", fv), ("semgrep", fs)):
        tp, fp = precision(gt, f, args.window, args.cwe_match, idx)
        print(f"{name:>8} precision proxy: TP={tp} FP(good*)={fp}"
              f" -> {tp/(tp+fp)*100 if tp+fp else 0:.0f}%")

    # Juliet's variant suffix says how hard the flow is. `_01` is a straight-line
    # single-file sink; `_02`.._45 add intra-file control/data flow; a trailing
    # letter (`_51a`, `_81_bad`) means source and sink live in DIFFERENT files, so
    # a miss there is an analysis-scope limit (both engines run intrafile taint),
    # not a rule gap. Splitting them keeps the two causes from being confused.
    print()
    for label, pred in (("baseline _01", lambda b: _variant(b) == "01"),
                        ("intra-file _02.._45", lambda b: _variant(b) not in (None, "01")
                         and not _multifile(b)),
                        ("cross-file _5x.._8x", _multifile)):
        sub = {k: v for k, v in gt.items() if pred(k)}
        if not sub:
            continue
        a = sum(1 for k in sub if dv.get(k)); b = sum(1 for k in sub if ds.get(k))
        print(f"{label:>22}  units={len(sub):<6} vygl {a/len(sub)*100:>4.0f}%   "
              f"semgrep {b/len(sub)*100:>4.0f}%")

    # The payload: flaws semgrep catches and vygl misses, clustered by CWE.
    miss = collections.defaultdict(list)
    for base, (cwe, lines) in gt.items():
        if ds.get(base) and not dv.get(base):
            miss[cwe].append((base, lines))
    print(f"\n=== FN clusters: semgrep hits, vygl misses "
          f"({sum(len(v) for v in miss.values())} units) ===")
    sg_rules = collections.defaultdict(collections.Counter)
    by_file = collections.defaultdict(list)
    for base, line, cwes, rule in fs:
        by_file[base].append((line, cwes, rule))
    for cwe, items in sorted(miss.items(), key=lambda kv: -len(kv[1])):
        for base, lines in items:
            for line, cwes, rule in by_file.get(base, ()):
                if any(abs(line - fl) <= args.window for fl in lines) and _cwe_ok(cwe, cwes, args.cwe_match):
                    sg_rules[cwe][rule] += 1
        top = ", ".join(f"{r.split('.')[-1]} x{n}" for r, n in sg_rules[cwe].most_common(2))
        print(f"\nCWE-{cwe}  {len(items)} missed units   [semgrep: {top}]")
        for base, lines in sorted(items)[:args.examples]:
            path = idx.get(base, base)
            src = []
            try:
                all_lines = open(path, encoding="utf-8", errors="replace").read().splitlines()
                for fl in lines:
                    if 0 < fl <= len(all_lines):
                        src.append(f"L{fl}: {all_lines[fl-1].strip()[:110]}")
            except OSError:
                pass
            print(f"  {os.path.relpath(path)}")
            for s in src:
                print(f"      {s}")


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--manifest", default=MANIFEST)
    p.add_argument("--root", default=ROOT)
    p.add_argument("--window", type=int, default=3)
    p.add_argument("--files", help="newline-delimited list of files actually scanned")
    p.add_argument("--cwe-match", choices=["family", "exact", "any"], default="family")
    p.add_argument("--all-categories", action="store_true")
    p.add_argument("--examples", type=int, default=3)
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("recall"); r.add_argument("findings"); r.set_defaults(fn=cmd_recall)
    c = sub.add_parser("compare"); c.add_argument("vygl"); c.add_argument("semgrep")
    c.set_defaults(fn=cmd_compare)
    a = p.parse_args()
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main() or 0)
