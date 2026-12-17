#!/usr/bin/env python3
"""Step 5 tables from the run records in out/final (no scanning)."""
import json, math, glob, collections, pathlib
R = pathlib.Path('/home/user/vygl_evaluation')
F = R / 'out/final'

def wilson(k, n, z=1.96):
    if n == 0: return (None, None)
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n); h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return ((c-h)/d, (c+h)/d)

def mcnemar(b, c):
    n = b + c
    if n == 0: return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k+1)) / 2**n)

def load(run, side):
    return {json.loads(l)['id']: json.loads(l) for l in open(F / run / f'outcomes.{side}.jsonl')}

def conf(run, side):
    return json.load(open(F / run / 'summary.json'))[side]['summary']['confusion_site_level']

CFG = [('A  vygl 0.4.1', 'A', 'vygl'), ('A- 0.4.1 without audit tier', 'A', 'vygl-no-audit'),
       ('B  vygl post-audit', 'B', 'vygl'), ('B- post-audit without audit tier', 'B', 'vygl-no-audit'),
       ('C  semgrep-rules / semgrep', 'B', 'semgrep-rules'), ("C' semgrep-rules / opengrep", 'Cprime', 'semgrep-rules')]
out = {}
for corpus in ('heldout', 'dev-cve'):
    print(f'\n## {corpus}')
    print(f"{'config':36} TP  FP  FN  TN   prec  [95% CI]        recall [95% CI]        F1     acc   unres(+/-)")
    rows = {}
    for name, run, side in CFG:
        c = conf(f'{corpus}-{run}', side)
        tp, fp, fn, tn = c['TP'], c['FP'], c['FN'], c['TN']
        pl, ph = wilson(tp, tp+fp); rl, rh = wilson(tp, tp+fn)
        acc = (tp+tn)/(tp+fp+fn+tn)
        f = lambda x: '  n/a' if x is None else f'{x:5.3f}'
        print(f"{name:36} {tp:3} {fp:3} {fn:3} {tn:3}  {f(c['precision'])} [{f(pl)},{f(ph)}]  {f(c['recall'])} [{f(rl)},{f(rh)}]  {f(c['f1'])}  {acc:5.3f}  {c['positives_unresolved']}/{c['negatives_unresolved']}")
        rows[name] = dict(TP=tp, FP=fp, FN=fn, TN=tn, precision=c['precision'], precision_ci=[pl, ph], recall=c['recall'],
                          recall_ci=[rl, rh], f1=c['f1'], accuracy=acc, positives_unresolved=c['positives_unresolved'],
                          negatives_unresolved=c['negatives_unresolved'], negatives_removed=c.get('negatives_removed'))
    out[corpus] = {'table': rows, 'paired': {}}
    # paired tests on detection (TP vs not) and on credited detection (detected AND not persisted)
    sides = {n: load(f'{corpus}-{run}', side) for n, run, side in CFG}
    def det(o): return o['detection'] == 'detected'
    def credit(o): return o['detection'] == 'detected' and o['discrimination'] in ('discriminated', 'site_removed')
    def fp(o): return o.get('site_negative') == 'flagged' or o['discrimination'] == 'persisted'
    for x, y in (('B  vygl post-audit', 'A  vygl 0.4.1'), ('B  vygl post-audit', 'C  semgrep-rules / semgrep'),
                 ('B  vygl post-audit', "C' semgrep-rules / opengrep"), ('B  vygl post-audit', 'B- post-audit without audit tier'),
                 ('A  vygl 0.4.1', 'C  semgrep-rules / semgrep')):
        ids = sorted(set(sides[x]) & set(sides[y]))
        res = {}
        for label, fn_ in (('detected', det), ('detected_and_discriminated', credit)):
            b = sum(1 for i in ids if fn_(sides[x][i]) and not fn_(sides[y][i]))
            c = sum(1 for i in ids if fn_(sides[y][i]) and not fn_(sides[x][i]))
            res[label] = {'only_first': b, 'only_second': c, 'mcnemar_exact_p': round(mcnemar(b, c), 4)}
        print(f"  {x.strip()}  vs  {y.strip()}: detected only-first {res['detected']['only_first']} / only-second {res['detected']['only_second']} (p={res['detected']['mcnemar_exact_p']}); "
              f"credited {res['detected_and_discriminated']['only_first']} / {res['detected_and_discriminated']['only_second']} (p={res['detected_and_discriminated']['mcnemar_exact_p']})")
        out[corpus]['paired'][f'{x.strip()} vs {y.strip()}'] = res
    vals = collections.Counter(o.get('site_negative') for o in sides['B  vygl post-audit'].values())
    print('  site_negative values (B):', dict(vals), ' discrimination:', dict(collections.Counter(o['discrimination'] for o in sides['B  vygl post-audit'].values())))
    if corpus == 'heldout':
        lab = {json.load(open(f))['cve']: json.load(open(f)) for f in glob.glob(str(R / 'heldout/h1/labels/*.json'))}
        for flag in (False, True):
            ids = [i for i in sides['B  vygl post-audit'] if bool(lab[i].get('sink_unchanged_by_fix')) == flag]
            line = f"  sink_unchanged_by_fix={flag} (n={len(ids)}): "
            for n in ('A  vygl 0.4.1', 'B  vygl post-audit', 'C  semgrep-rules / semgrep'):
                d = sum(det(sides[n][i]) for i in ids); cr = sum(credit(sides[n][i]) for i in ids); pe = sum(sides[n][i]['discrimination'] == 'persisted' for i in ids)
                line += f"{n.split()[0]} detected {d}, credited {cr}, persisted {pe}; "
                out[corpus].setdefault('by_sink_unchanged', {}).setdefault(str(flag), {})[n.strip()] = {'n': len(ids), 'detected': d, 'credited': cr, 'persisted': pe}
            print(line)
        eco = {i: lab[i]['ecosystem'] for i in lab}
        for n in ('A  vygl 0.4.1', 'B  vygl post-audit', 'C  semgrep-rules / semgrep'):
            c = collections.Counter(eco[i] for i, o in sides[n].items() if det(o))
            print(f'  detected per ecosystem {n.split()[0]}:', dict(c))
            out[corpus].setdefault('detected_per_ecosystem', {})[n.strip()] = dict(c)
json.dump(out, open(F / 'step5_cve_tables.json', 'w'), indent=1)
