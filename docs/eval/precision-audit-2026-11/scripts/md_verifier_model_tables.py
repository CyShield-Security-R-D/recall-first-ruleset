#!/usr/bin/env python3
"""Markdown tables for one verifier model's three runs, for PRECISION-AUDIT.md / RESULTS.md.

    md_verifier_model_tables.py <model>      e.g. qwen4-35b-a3b, deepseek-v4.1-flash-1017

Reads out/verify-repeats/tables.json (verify_repeats_tables.py) and
out/verify-repeats/closed_after_fix_runs.<model>.json (closed_after_fix_runs.py) and prints
the held-out, development and production tables; values per run, run 1 first. Nothing is
typed in by hand."""
import json, pathlib, sys

R = pathlib.Path('/home/user/vygl_evaluation')
model = sys.argv[1]
T = json.load(open(R / 'out/verify-repeats/tables.json'))
C = json.load(open(R / f'out/verify-repeats/closed_after_fix_runs.{model}.json'))['results']
ORDER = ['Vygl Sense', 'Vygl Focus', 'semgrep-rules', 'GitLab SAST rules']
runs = lambda x: ', '.join(str(v) for v in x['runs'])
rng = lambda x, f: f'{f(x["min"])}–{f(x["max"])}'
pct = lambda v: f'{100 * v:.1f}'

def cve(corpus, title, note):
    print(f'**{title}** {note}\n')
    print('| Ruleset | TP, no verifier | TP | FP | precision | F1 | credited | closed %: mean (range) | same keep/drop in all 3 runs |')
    print('|---|--:|---|---|---|---|---|---|--:|')
    for name in ORDER:
        r = T['cve'][model][corpus][name]
        assert r['runs_available'] == 3, (corpus, name, r['runs_available'])
        cp = [x['closed_pct'] for x in C[corpus][name]['runs']]
        closed = f'{C[corpus][name]["closed_pct_mean"]:.1f} ({min(cp):.1f}–{max(cp):.1f})'
        print(f'| {name} | {r["no_verifier"]["TP"]} | {runs(r["TP"])} | {runs(r["FP"])} | '
              f'{rng(r["precision"], pct)}% | {rng(r["f1"], lambda v: f"{v:.3f}")} | {runs(r["credited"])} | '
              f'{closed} | {pct(r["agreement"]["keep_drop_all_runs"])}% |')
    print()

cve('heldout', 'Held-out, 252 CVEs', '(values per run, run 1 first)')
cve('dev', 'Development corpus, 319 eligible', '(in-sample for vygl-rules)')
print('**Production, 12 codebases**\n')
print('| Ruleset | findings | left to triage (kept) | confirmed sites | uncertain | same keep/drop in all runs |')
print('|---|--:|---|---|---|--:|')
for name in ORDER:
    p = T['production'][model][name]
    assert p['runs_available'] == 3, (name, p['runs_available'])
    print(f'| {name} | {p["findings"]:,} | {runs(p["kept"])} | {runs(p["confirmed_sites"])} | '
          f'{runs(p["uncertain"])} | {pct(p["agreement"]["keep_drop_all_runs"])}% |')
