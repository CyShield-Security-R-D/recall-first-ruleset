#!/usr/bin/env python3
"""Step 6 tables from run records (no scanning): corrected harness.
  stage 1 (64)      out/final-tsfix/heldout-{A,B,Cprime}
  stages 2-4 (188)  out/final-h2/heldout2-{A,B,Bp,Cprime}
  pooled (252)      the two above, for configurations that did not change after stage 1
  dev (319)         out/final-tsfix/dev-cve-{A,B,Cprime}
Confusion counts are recomputed from per-case outcomes so that pooling is exact."""
import json, math, glob, collections, pathlib
R = pathlib.Path('/home/user/vygl_evaluation')

def wilson(k, n, z=1.96):
    if not n: return [None, None]
    p = k/n; d = 1+z*z/n; c = p+z*z/(2*n); h = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [(c-h)/d, (c+h)/d]

def mcnemar(b, c):
    n = b+c
    if n == 0: return 1.0
    return min(1.0, 2*sum(math.comb(n, i) for i in range(min(b, c)+1))/2**n)

def load(d, side):
    return {json.loads(l)['id']: json.loads(l) for l in open(R/d/f'outcomes.{side}.jsonl')}

det = lambda o: o['detection'] == 'detected'
credit = lambda o: det(o) and o['discrimination'] in ('discriminated', 'site_removed')

def confusion(outs):
    tp = sum(det(o) for o in outs); fn = sum(o['detection'] == 'not_detected' for o in outs)
    fp = sum(o.get('site_negative') == 'flagged' for o in outs); tn = sum(o.get('site_negative') == 'clean' for o in outs)
    pu = sum(o['detection'] == 'unresolved' for o in outs)
    prec = tp/(tp+fp) if tp+fp else None; rec = tp/(tp+fn) if tp+fn else None
    f1 = 2*prec*rec/(prec+rec) if prec and rec else None
    return dict(n=len(outs), TP=tp, FP=fp, FN=fn, TN=tn, precision=prec, precision_ci=wilson(tp, tp+fp), recall=rec,
                recall_ci=wilson(tp, tp+fn), f1=f1, accuracy=(tp+tn)/(tp+fp+fn+tn), credited=sum(credit(o) for o in outs),
                persisted=sum(o['discrimination'] == 'persisted' for o in outs), detection_unresolved=pu)

S1, S2, DV = 'out/final-tsfix/heldout-', 'out/final-h2/heldout2-', 'out/final-tsfix/dev-cve-'
SETS = {
 'stage1 (64)': {'A': load(S1+'A', 'vygl'), 'A-': load(S1+'A', 'vygl-no-audit'), 'B': load(S1+'B', 'vygl'), 'B-': load(S1+'B', 'vygl-no-audit'),
                 'C': load(S1+'B', 'semgrep-rules'), "C'": load(S1+'Cprime', 'semgrep-rules')},
 'stages2-4 (188)': {'A': load(S2+'A', 'vygl'), 'A-': load(S2+'A', 'vygl-no-audit'), 'B': load(S2+'B', 'vygl'), 'B-': load(S2+'B', 'vygl-no-audit'),
                     "B'": load(S2+'Bp', 'vygl'), "B'-": load(S2+'Bp', 'vygl-no-audit'), 'C': load(S2+'B', 'semgrep-rules'), "C'": load(S2+'Cprime', 'semgrep-rules')},
 'dev (319 eligible)': {'A': load(DV+'A', 'vygl'), 'A-': load(DV+'A', 'vygl-no-audit'), 'B': load(DV+'B', 'vygl'), 'B-': load(DV+'B', 'vygl-no-audit'),
                        'C': load(DV+'B', 'semgrep-rules'), "C'": load(DV+'Cprime', 'semgrep-rules')},
}
SETS['pooled (252)'] = {k: {**SETS['stage1 (64)'][k], **SETS['stages2-4 (188)'][k]} for k in ('A', 'A-', 'B', 'B-', 'C', "C'")}
for name in SETS:
    SETS[name] = {k: {i: o for i, o in v.items() if o.get('eligible', True)} for k, v in SETS[name].items()}
PAIRS = [('A', 'C'), ('B', 'C'), ("B'", 'C'), ("B'", 'A'), ("B'", 'B'), ('B', 'A'), ('B', 'B-'), ('A', 'A-'), ('C', "C'")]
out = {}
f = lambda x: ' n/a ' if x is None else f'{100*x:5.1f}'
for name in ('stage1 (64)', 'stages2-4 (188)', 'pooled (252)', 'dev (319 eligible)'):
    S = SETS[name]; out[name] = {'table': {}, 'paired': {}}
    print(f'\n## {name}')
    print('cfg    n   TP  FP  FN  TN   prec [95% CI]        recall [95% CI]       F1     acc   credited persisted unres')
    for k, v in S.items():
        c = confusion(list(v.values())); out[name]['table'][k] = c
        print(f"{k:4} {c['n']:4} {c['TP']:4} {c['FP']:3} {c['FN']:3} {c['TN']:3}  {f(c['precision'])} [{f(c['precision_ci'][0])},{f(c['precision_ci'][1])}]  "
              f"{f(c['recall'])} [{f(c['recall_ci'][0])},{f(c['recall_ci'][1])}]  {c['f1'] or 0:.3f}  {c['accuracy']:.3f}   {c['credited']:4}   {c['persisted']:4}   {c['detection_unresolved']}")
    for x, y in PAIRS:
        if x not in S or y not in S: continue
        ids = sorted(set(S[x]) & set(S[y])); r = {}
        for lab, fn_ in (('detected', det), ('credited', credit)):
            b = sum(fn_(S[x][i]) and not fn_(S[y][i]) for i in ids); c = sum(fn_(S[y][i]) and not fn_(S[x][i]) for i in ids)
            r[lab] = {'only_first': b, 'only_second': c, 'p': round(mcnemar(b, c), 5)}
        out[name]['paired'][f'{x} vs {y}'] = r
        print(f"  {x:3} vs {y:3}: detected {r['detected']['only_first']:3} / {r['detected']['only_second']:3}  p={r['detected']['p']:<8} credited {r['credited']['only_first']:3} / {r['credited']['only_second']:3}  p={r['credited']['p']}")
# held-out breakdowns on the pooled set
lab = {}
for fpath in glob.glob(str(R/'heldout/h1/labels/*.json')):
    d = json.load(open(fpath)); lab[d['cve']] = d
P = SETS['pooled (252)']
eco = collections.defaultdict(lambda: collections.Counter())
for k in ('A', 'B', 'C'):
    for i, o in P[k].items():
        eco[lab[i]['ecosystem']]['n_'+k] += 1; eco[lab[i]['ecosystem']][k] += det(o)
out['pooled_by_ecosystem'] = {e: dict(v) for e, v in eco.items()}
print('\npooled by ecosystem (n, A, B, C detected):')
for e, v in sorted(eco.items(), key=lambda t: -t[1]['n_A']): print(f"  {e:10} {v['n_A']:3}  {v['A']:3} {v['B']:3} {v['C']:3}")
cls = collections.defaultdict(lambda: collections.Counter())
for k in ('A', 'B', 'C'):
    for i, o in P[k].items(): cls[o['class']]['n_'+k] += 1; cls[o['class']][k] += det(o)
out['pooled_by_class'] = {e: dict(v) for e, v in cls.items()}
print('pooled by class (n, A, B, C detected), n>=5:')
for e, v in sorted(cls.items(), key=lambda t: -t[1]['n_A']):
    if v['n_A'] >= 5: print(f"  {e:20} {v['n_A']:3}  {v['A']:3} {v['B']:3} {v['C']:3}")
for flag in (False, True):
    ids = [i for i in P['A'] if bool(lab[i].get('sink_unchanged_by_fix')) == flag]
    row = {k: {'n': len(ids), 'detected': sum(det(P[k][i]) for i in ids), 'credited': sum(credit(P[k][i]) for i in ids)} for k in ('A', 'B', 'C')}
    out.setdefault('pooled_by_sink_unchanged', {})[str(flag)] = row
    print(f'sink_unchanged_by_fix={flag}:', row)
json.dump(out, open(R/'out/final-h2/step6_tables.json', 'w'), indent=1)
