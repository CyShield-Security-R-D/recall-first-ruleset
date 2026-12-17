#!/usr/bin/env python3
"""Integrity check for an OpenRouter verifier model before any result is read:
every verdict file complete and error-free, every call served by the pinned upstream and model,
no reasoning tokens; token totals and cost.   check_openrouter_runs.py <tag> <upstream name>"""
import collections, glob, json, pathlib, sys
R = pathlib.Path('/home/user/vygl_evaluation'); tag, upstream = sys.argv[1], sys.argv[2]
ok = True; calls = 0; pt = ct = rt = 0; cost = 0.0; prov = collections.Counter(); models = collections.Counter()
for n in (1, 2, 3):
    for base, sets in ((R / f'out/cve-verify-{tag}', [f'{c}-{k}' for c in ('heldout', 'dev') for k in 'BACG']),
                       (R / f'out/prod/{tag}', ['vygl-B', 'semgrep', 'gitlab', 'vygl-A'])):
        d = base if n == 1 else base / f'run{n}'
        for s in sets:
            src = (R / 'out/cve-verify' / f'{s}.findings.json') if 'cve' in str(base) else (R / 'out/prod' / f'{s}.findings.json')
            nf = len(json.load(open(src)))
            v = d / f'{s}.verdicts.json'
            if not v.exists():
                print('MISSING', v); ok = False; continue
            vs = json.load(open(v))
            det = json.load(open(d / f'{s}.verdicts.detail.json'))
            err = sum(1 for x in det if (x.get('ai_verification') or {}).get('error'))
            none = sum(1 for x in vs if x.get('verdict') is None)
            if len(vs) != nf or err or none:
                print('PROBLEM', v, 'rows', len(vs), 'expected', nf, 'errors', err, 'no verdict', none); ok = False
            for l in open(d / f'usage.{s}.jsonl'):
                x = json.loads(l); calls += 1; prov[x['provider']] += 1; models[x['model']] += 1
                u = x['usage'] or {}; pt += u.get('prompt_tokens', 0); ct += u.get('completion_tokens', 0)
                rt += (u.get('completion_tokens_details') or {}).get('reasoning_tokens') or 0; cost += u.get('cost') or 0
if set(prov) != {upstream}: print('UPSTREAM MISMATCH', dict(prov)); ok = False
if rt: print('REASONING TOKENS', rt); ok = False
print(f'{tag}: calls {calls}, upstream {dict(prov)}, model {dict(models)}, prompt {pt:,} completion {ct:,} reasoning {rt}, cost ${cost:.2f}')
print('INTEGRITY OK' if ok else 'INTEGRITY FAILED')
