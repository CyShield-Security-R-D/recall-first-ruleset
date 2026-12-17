#!/usr/bin/env python3
"""Tables for report section 30 (three verifier models, three runs each), generated from
out/verify-repeats/tables.json and closed_after_fix_runs[.<model>].json, so every figure comes
from the data files. Prints HTML table blocks to stdout; prose is written by hand around them.
    artifact_verifier_models_section.py > out/artifact/part4h.tables.html"""
import json, pathlib
R = pathlib.Path('/home/user/vygl_evaluation')
T = json.load(open(R / 'out/verify-repeats/tables.json'))
import sys
MODELS = sys.argv[1].split(',') if len(sys.argv) > 1 else ['glm-5.3-flash', 'qwen4-35b-a3b', 'deepseek-v4.1-flash-1017']
CAF = {m: R / 'out/verify-repeats' / ('closed_after_fix_runs.json' if m == 'glm-5.3-flash' else f'closed_after_fix_runs.{m}.json') for m in MODELS}
RULESETS = [('Vygl Sense', 'vy'), ('Vygl Focus', 'vy'), ('semgrep-rules', 'sg'), ('GitLab SAST rules', 'ck')]


def rng(sp, fmt='{:d}', scale=1):
    a, b = sp['min'] * scale, sp['max'] * scale
    return fmt.format(a) if fmt.format(a) == fmt.format(b) else f"{fmt.format(a)}&ndash;{fmt.format(b)}"


def pct(x):
    return f'{100 * x:.0f}%'


def cve_table(corpus, caption):
    rows = []
    for name, cls in RULESETS:
        for i, m in enumerate(MODELS):
            r = T['cve'].get(m, {}).get(corpus, {}).get(name)
            if not r or r['runs_available'] < 3:
                continue
            caf = json.load(open(CAF[m]))['results'][corpus][name]
            # from the raw counts, rounded once (closed_pct in the JSON is already rounded to 0.1)
            raw = [int(100 * x["closed"] / (x["closed"] + x["still_fires"]) + 0.5) for x in caf["runs"]]  # half up
            closed = f"{min(raw)}&ndash;{max(raw)}%" if min(raw) != max(raw) else f"{min(raw)}%"
            none_tp = r['no_verifier']['TP']
            rows.append(f'      <tr class="{cls} ver"><td>{name if i == 0 else ""}</td><td>{none_tp if i == 0 else ""}</td><td>{m}</td>'
                        f"<td>{rng(r['TP'])}</td><td>{rng(r['FP'])}</td><td>{rng(r['precision'], '{:.1f}', 100)}%</td>"
                        f"<td>{rng(r['f1'], '{:.3f}')}</td><td>{closed}</td><td>{pct(r['agreement']['keep_drop_all_runs'])}</td></tr>")
    return (f'  <div class="tscroll" tabindex="0" role="region" aria-label="{caption}">\n  <table class="wide">\n'
            f'    <caption>{caption}</caption>\n'
            '    <thead><tr><th>Ruleset</th><th>TP, no verifier</th><th>Verifier</th><th>TP</th><th>FP</th><th>Precision</th><th>F1</th>'
            '<th>Closed after fix</th><th>Same keep/drop in all 3 runs</th></tr></thead>\n    <tbody>\n'
            + '\n'.join(rows) + '\n    </tbody>\n  </table>\n  </div>')


def prod_table(caption):
    rows = []
    for name, cls in RULESETS:
        for i, m in enumerate(MODELS):
            r = T['production'].get(m, {}).get(name)
            if not r or r['runs_available'] < 3:
                continue
            rows.append(f'      <tr class="{cls} ver"><td>{name if i == 0 else ""}</td><td>{format(r["findings"], ",") if i == 0 else ""}</td><td>{m}</td>'
                        f"<td>{rng(r['kept'])}</td><td>{rng(r['confirmed_sites'])}</td><td>{rng(r['uncertain'])}</td>"
                        f"<td>{pct(r['agreement']['keep_drop_all_runs'])}</td></tr>")
    return (f'  <div class="tscroll" tabindex="0" role="region" aria-label="{caption}">\n  <table class="wide">\n'
            f'    <caption>{caption}</caption>\n'
            '    <thead><tr><th>Ruleset</th><th>Findings</th><th>Verifier</th><th>Left to triage</th><th>Confirmed sites</th>'
            '<th>Uncertain</th><th>Same keep/drop in all 3 runs</th></tr></thead>\n    <tbody>\n'
            + '\n'.join(rows) + '\n    </tbody>\n  </table>\n  </div>')


print(cve_table('heldout', '252 held-out CVEs &middot; three verifier models, three runs each &middot; production policy &middot; ranges over the runs'))
print(prod_table('12 production codebases &middot; three verifier models, three runs each &middot; ranges over the runs'))
print(cve_table('dev', '401-CVE development corpus &middot; three verifier models, three runs each &middot; ranges over the runs'))
