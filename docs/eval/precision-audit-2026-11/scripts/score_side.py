#!/usr/bin/env python3
"""Score one ruleset on a CVE corpus with the repository's own scorer (scan + decide).

    score_side.py --name <side> --root <rules root> --engine opengrep|semgrep \
        --cve-root <trees> --run-dir <out> [--security-only] [--ablate-audit] <groundtruth.yaml ...>

Same code path as benchmark/score_cve.py (scan_corpus, collect_evidence, decide, summarize,
write_run), with the scorer's routing from work/vygl-rules (branch library-sinks): every
rule directory whose rules apply to a target's language. No scan cache. --ablate-audit also
writes a '<side>-no-audit' side decided on the same evidence with -audit rules dropped."""
import argparse, importlib.util, os, sys
T = '/home/user/vygl_evaluation/work/vygl-rules'
sys.path.insert(0, T)
os.environ['PATH'] = f"/home/user/vygl_evaluation/bin:/home/user/vygl_evaluation/.venv/bin:{os.environ['PATH']}"
spec = importlib.util.spec_from_file_location('sc', os.path.join(T, 'benchmark', 'score_cve.py'))
sc = importlib.util.module_from_spec(spec); spec.loader.exec_module(sc)
cve, E = sc.cve, sc.E
assert cve.__file__.startswith(T), cve.__file__
ap = argparse.ArgumentParser()
ap.add_argument('groundtruth', nargs='+'); ap.add_argument('--name', required=True); ap.add_argument('--root', required=True)
ap.add_argument('--engine', default='semgrep'); ap.add_argument('--cve-root', required=True); ap.add_argument('--run-dir', required=True)
ap.add_argument('--security-only', action='store_true'); ap.add_argument('--ablate-audit', action='store_true')
a = ap.parse_args()
entries = cve.load_groundtruth(a.groundtruth)
opts = E.ScanOptions(rule_timeout=30, max_target_bytes=1_000_000)
eng = E.identify_engine(a.engine)
side = cve.Side(a.name, eng, os.path.abspath(a.root), opts)
recs = cve.scan_corpus(entries, side, a.cve_root, E.ScanCache(None), 14400, progress=lambda m: print(f'   {m}', file=sys.stderr))
cases = cve.collect_evidence(entries, recs, a.cve_root)
sides = {}
variants = [(a.name, {})] + ([(a.name + '-no-audit', {'drop_audit': True})] if a.ablate_audit else [])
for name, extra in variants:
    cfg = cve.ScoreConfig(window=3, security_only=a.security_only, **extra)
    outcomes = [cve.decide(c, cfg) for c in cases]
    summ = cve.summarize(cases, outcomes)
    unresolved = cve.unresolved_listing(outcomes); strict = cve.incomplete_required(cases)
    print(sc.render(name, summ, unresolved))
    sides[name] = (cases, outcomes, summ, unresolved, strict)
print('scan states:', E.status_counts(recs.values()))
print('unloadable:', {k: len(v) for k, v in cve.config_health(recs).items()})
langs = sorted({s["lang"] for c in cases for s in c["sites"] if s["lang"]})
meta = {'schema': 'vygl.cve-run/1', 'side': a.name, 'engine': eng.as_dict(), 'root': os.path.abspath(a.root),
        'security_only': a.security_only, 'groundtruth': a.groundtruth, 'scorer': cve.__file__,
        'routing': {lang: list(side.config_for(lang).paths) for lang in langs}}
sc.write_run(a.run_dir, meta, sides)
