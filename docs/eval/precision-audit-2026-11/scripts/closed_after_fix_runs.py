#!/usr/bin/env python3
"""Closed after fix, per verifier run: among CVEs whose vulnerable version is caught, the share
whose alert is gone on the fixed version after the verifier (policy drop_fp, the production
setting). Source: _outcomes['drop_fp'] in <run dir>/<corpus>-<ruleset>.score.json, one triple
[detection, discrimination, site_negative] per CVE.

    caught       = detection 'detected'
    closed       = caught and discrimination 'discriminated'
    still_fires  = caught and 'persisted'
    site_removed = caught and 'site_removed'   (excluded from the percentage)
    undecided    = caught and 'unresolved'     (excluded from the percentage)
    closed %     = closed / (closed + still_fires)

    closed_after_fix_runs.py <model>     -> out/verify-repeats/closed_after_fix_runs[.<model>].json
glm-5.3-flash writes the original file name (closed_after_fix_runs.json); other models add their
name. Reproduces the published glm-5.3-flash file exactly."""
import collections, json, pathlib, sys

R = pathlib.Path('/home/user/vygl_evaluation')
MODELS = {'glm-5.3-flash': 'out/cve-verify', 'qwen3.8-27b': 'out/cve-verify-qwen',
          'qwen4-35b-a3b': 'out/cve-verify-qwen4', 'deepseek-v4.1-flash-1017': 'out/cve-verify-dsv41flash'}
RULESETS = {'A': 'Vygl Sense', 'B': 'Vygl Focus', 'C': 'semgrep-rules', 'G': 'GitLab SAST rules'}
UPSTREAM = {'qwen4-35b-a3b': 'OpenRouter, pinned to Alibaba (quantisation not disclosed)',
            'deepseek-v4.1-flash-1017': 'OpenRouter, pinned to DeepInfra fp8'}


def one(score_path):
    o = json.load(open(score_path))['_outcomes']['drop_fp']
    c = collections.Counter(disc for det, disc, _ in o.values() if det == 'detected')
    caught = sum(c.values())
    closed, still = c['discriminated'], c['persisted']
    return {'caught': caught, 'closed': closed, 'still_fires': still, 'site_removed': c['site_removed'],
            'undecided': c['unresolved'],
            'closed_pct': round(100 * closed / (closed + still), 1) if closed + still else None}


def main(model):
    base = R / MODELS[model]
    dirs = [base, base / 'run2', base / 'run3']
    res = {}
    for corpus in ('heldout', 'dev'):
        for k, name in RULESETS.items():
            runs = [one(d / f'{corpus}-{k}.score.json') for d in dirs if (d / f'{corpus}-{k}.score.json').exists()]
            if not runs:
                continue
            p = [r['closed_pct'] for r in runs if r['closed_pct'] is not None]
            res.setdefault(corpus, {})[name] = {'runs': runs, 'closed_pct_mean': round(sum(p) / len(p), 1),
                                                'closed_pct_min': min(p), 'closed_pct_max': max(p)}
    out = {'schema': 'vygl.closed-after-fix-runs/1', 'verifier': model, 'policy': 'drop_fp (production)',
           'definition': 'closed % = closed / (closed + still fires) among caught cases; site removed or undecidable excluded',
           'findings_scored': '22 Nov 2026 scoring (scorer with the TypeScript correction, before the 7 Dec routing correction)',
           'runs': [str(d.relative_to(R)) for d in dirs if d.exists()]}
    if model in UPSTREAM:
        out['upstream'] = UPSTREAM[model]
    out['results'] = res
    name = 'closed_after_fix_runs.json' if model == 'glm-5.3-flash' else f'closed_after_fix_runs.{model}.json'
    path = R / 'out/verify-repeats' / name
    if len(sys.argv) > 2 and sys.argv[2] == '--check':
        old = json.load(open(path))
        print('identical' if old == out else 'DIFFERS')
        return
    path.write_text(json.dumps(out, indent=1))
    for corpus, rows in res.items():
        for name_, r in rows.items():
            print(f"{model:26} {corpus:7} {name_:18} " + ' / '.join(f"{x['closed']}/{x['closed'] + x['still_fires']} ({x['closed_pct']})" for x in r['runs'])
                  + f"  mean {r['closed_pct_mean']}")


if __name__ == '__main__':
    main(sys.argv[1])
