#!/usr/bin/env python3
"""Three runs per verifier model: per-run results, spread, and run-to-run agreement.

Run 1: out/cve-verify/<tag>.*, out/cve-verify-qwen/<tag>.*, out/prod/<k>.verdicts.json,
out/prod/qwen/<k>.verdicts.json. Runs 2-3: the same paths under run2/, run3/.
Writes out/verify-repeats/tables.json and prints a summary. Production policy = drop only
a false_positive verdict."""
import json, collections, itertools, pathlib, statistics
R = pathlib.Path('/home/user/vygl_evaluation')
MODELS = {'glm-5.3-flash': (R / 'out/cve-verify', R / 'out/prod'),
          'qwen3.8-27b': (R / 'out/cve-verify-qwen', R / 'out/prod/qwen'),
          # through OpenRouter, one pinned upstream each (scripts/run_openrouter_verify.sh)
          'qwen4-35b-a3b': (R / 'out/cve-verify-qwen4', R / 'out/prod/qwen4'),
          'deepseek-v4.1-flash-1017': (R / 'out/cve-verify-dsv41flash', R / 'out/prod/dsv41flash')}
import os
# Only models whose runs are complete and integrity-checked: VERIFY_MODELS="glm-5.3-flash,qwen4-35b-a3b"
if os.environ.get('VERIFY_MODELS'):
    MODELS = {m: MODELS[m] for m in os.environ['VERIFY_MODELS'].split(',')}
RULESETS = {'A': 'Vygl Sense', 'B': 'Vygl Focus', 'C': 'semgrep-rules', 'G': 'GitLab SAST rules'}
PROD = {'vygl-A': 'Vygl Sense', 'vygl-B': 'Vygl Focus', 'semgrep': 'semgrep-rules', 'gitlab': 'GitLab SAST rules'}

def rundir(base, n):
    return base if n == 1 else base / f'run{n}'

def keep(v):
    return (v or {}).get('verdict') != 'false_positive'

def agreement(runs):
    """runs: list of verdict lists (same order). -> pairwise keep/drop agreement, all-3 agreement,
    share of findings whose keep/drop changes between runs, same-verdict share."""
    n = len(runs[0]); assert all(len(r) == n for r in runs)
    pair = [sum(keep(a[i]) == keep(b[i]) for i in range(n)) / n for a, b in itertools.combinations(runs, 2)]
    all3 = sum(len({keep(r[i]) for r in runs}) == 1 for i in range(n)) / n
    same = sum(len({(r[i] or {}).get('verdict') for r in runs}) == 1 for i in range(n)) / n
    return {'findings': n, 'keep_drop_pairwise_mean': sum(pair) / len(pair), 'keep_drop_all_runs': all3,
            'flip_share': 1 - all3, 'same_verdict_all_runs': same}

def spread(vals):
    return {'runs': vals, 'mean': statistics.mean(vals), 'min': min(vals), 'max': max(vals)}

out = {'cve': {}, 'production': {}}
for model, (cbase, pbase) in MODELS.items():
    for corpus in ('heldout', 'dev'):
        for k, name in RULESETS.items():
            tag = f'{corpus}-{k}'
            scores, verdicts = [], []
            for n in (1, 2, 3):
                d = rundir(cbase, n)
                try:
                    scores.append(json.load(open(d / f'{tag}.score.json')))
                    verdicts.append(json.load(open(d / f'{tag}.verdicts.json')))
                except FileNotFoundError:
                    break
            if not scores:
                continue
            none = scores[0]['none']
            row = {'runs_available': len(scores), 'no_verifier': {x: none[x] for x in ('TP', 'FP', 'precision', 'recall', 'f1', 'credited')}}
            for m in ('TP', 'FP', 'precision', 'recall', 'f1', 'credited'):
                row[m] = spread([s['drop_fp'][m] for s in scores])
            if len(verdicts) > 1:
                row['agreement'] = agreement(verdicts)
            out['cve'].setdefault(model, {}).setdefault(corpus, {})[name] = row
    for k, name in PROD.items():
        findings = json.load(open(R / f'out/prod/{k}.findings.json'))
        runs = []
        for n in (1, 2, 3):
            p = rundir(pbase, n) / f'{k}.verdicts.json'
            if p.exists():
                runs.append(json.load(open(p)))
        if not runs:
            continue
        per = []
        for v in runs:
            c = collections.Counter((x or {}).get('verdict') for x in v)
            sites = {(f['_repo'], f['file_path'], f.get('start_line')) for f, x in zip(findings, v) if (x or {}).get('verdict') == 'true_positive'}
            per.append({'kept': len(v) - c['false_positive'], 'confirmed': c['true_positive'], 'confirmed_sites': len(sites),
                        'uncertain': c['uncertain']})
        row = {'findings': len(findings), 'runs_available': len(runs)}
        for m in ('kept', 'confirmed', 'confirmed_sites', 'uncertain'):
            row[m] = spread([p[m] for p in per])
        if len(runs) > 1:
            row['agreement'] = agreement(runs)
        out['production'].setdefault(model, {})[name] = row

d = R / 'out/verify-repeats'; d.mkdir(exist_ok=True)
(d / 'tables.json').write_text(json.dumps(out, indent=1))
pct = lambda x: f'{100 * x:.1f}'
for model, corpora in out['cve'].items():
    for corpus, rows in corpora.items():
        print(f'\n## {model} · {corpus}')
        for name, r in rows.items():
            tp, fp, p, f1 = r['TP'], r['FP'], r['precision'], r['f1']
            ag = r.get('agreement')
            print(f"  {name:18} runs {r['runs_available']}  TP {tp['runs']} (none {r['no_verifier']['TP']})  FP {fp['runs']}  "
                  f"P {pct(p['min'])}-{pct(p['max'])}  F1 {f1['min']:.3f}-{f1['max']:.3f}  credited {r['credited']['runs']}"
                  + (f"  keep/drop same in all runs {pct(ag['keep_drop_all_runs'])}%" if ag else ''))
for model, rows in out['production'].items():
    print(f'\n## {model} · production')
    for name, r in rows.items():
        ag = r.get('agreement')
        print(f"  {name:18} runs {r['runs_available']}  kept {r['kept']['runs']}  confirmed sites {r['confirmed_sites']['runs']}"
              + (f"  keep/drop same in all runs {pct(ag['keep_drop_all_runs'])}%" if ag else ''))
