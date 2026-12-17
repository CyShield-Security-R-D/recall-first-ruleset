#!/usr/bin/env python3
"""Held-out tier H1: turn labelled candidates into the stage sample, by rule.

    heldout_accept.py --dir heldout/h1 --stage 1

Inputs   <dir>/order.<eco>.jsonl          ordered lists from heldout_sample.py
         <dir>/labels/<CVE>.json          one file per labelled candidate, written by a
                                          labeller that saw the fix diff and no scanner
                                          output:
             {"cve", "status": "accept" | "reject", "reject_reason": "...",
              "sast_detectable": bool, "reason_if_not": "...",
              "entry": {<ground-truth entry in benchmark/groundtruth/cve/SCHEMA.md form>}}
         status "reject" = cannot be used at all (fix commit unfetchable, no source file
         in a covered language, fix is a version bump / not the security change, ...).
         sast_detectable false = usable, recorded, but outside the scored denominator.

Rule     Walk the ecosystems in a fixed round-robin by rank. A candidate enters the stage
         sample when it is labelled accept + sast_detectable, its ecosystem quota is not
         full, and its class has fewer than CAP cases. The walk stops per ecosystem when
         the quota is full. It FAILS (exit 2) if it needs a rank that has no label yet:
         no candidate may be skipped unlabelled.

Outputs  <dir>/stage<k>/heldout.yaml      scored entries (ground-truth format)
         <dir>/stage<k>/out_of_scope.yaml labelled, usable, not SAST-detectable (recorded)
         <dir>/stage<k>/funnel.json       every rank consumed and what happened to it
"""
import argparse, collections, json, pathlib, sys
import yaml

QUOTA = {'npm': 12, 'PyPI': 12, 'Maven': 10, 'Go': 10, 'Packagist': 8,
         'RubyGems': 4, 'NuGet': 4, 'crates.io': 4}
CAP_SHARE = 0.20


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dir', required=True)
    ap.add_argument('--stage', type=int, default=1)
    a = ap.parse_args()
    d = pathlib.Path(a.dir)
    quota = {e: q * a.stage for e, q in QUOTA.items()}
    cap = int(sum(quota.values()) * CAP_SHARE + 0.5)
    order = {e: [json.loads(l) for l in open(d / f'order.{e}.jsonl')] for e in QUOTA}
    labels, labels2 = {}, {}
    for f in (d / 'labels').glob('*.json'):
        x = json.loads(f.read_text())
        labels[x['cve']] = x
    for f in (d / 'labels2').glob('*.json'):
        x = json.loads(f.read_text())
        labels2[x['cve']] = x

    def site_agrees(e1, e2):
        """second labeller has a line within 10 of a first-labeller line in the same file"""
        l2 = {f['path']: f.get('lines') or [] for f in (e2 or {}).get('files') or []}
        return any(abs(a - b) <= 10 for f in e1.get('files') or []
                   for a in f.get('lines') or [] for b in l2.get(f['path'], []))

    pos = {e: 0 for e in QUOTA}
    got = collections.Counter()
    cls = collections.Counter()
    scored, oos, trail, missing, disagree = [], [], [], [], []
    progress = True
    while progress:
        progress = False
        for e in QUOTA:
            if got[e] >= quota[e] or pos[e] >= len(order[e]):
                continue
            c = order[e][pos[e]]
            lab, lab2 = labels.get(c['cve']), labels2.get(c['cve'])
            if lab is None or lab2 is None:
                missing.append((e, c['rank'], c['cve']))
                pos[e] = len(order[e])  # stop this ecosystem; report all gaps at once
                continue
            pos[e] += 1
            progress = True
            rec = {'ecosystem': e, 'rank': c['rank'], 'cve': c['cve']}
            a1, a2 = lab['status'] == 'accept', lab2['status'] == 'accept'
            d1, d2 = a1 and bool(lab.get('sast_detectable')), a2 and bool(lab2.get('sast_detectable'))
            rec['labeller1'] = 'reject' if not a1 else ('in scope' if d1 else 'out of scope')
            rec['labeller2'] = 'reject' if not a2 else ('in scope' if d2 else 'out of scope')
            if not a1 and not a2:
                rec['outcome'] = 'rejected: ' + lab.get('reject_reason', '')
            elif a1 and a2 and not d1 and not d2:
                rec['outcome'] = 'out of scope: ' + lab.get('reason_if_not', '')
                oos.append(lab['entry'])
            elif not (d1 and d2):
                rec['outcome'] = 'labellers disagree: ' + rec['labeller1'] + ' / ' + rec['labeller2']
                disagree.append({'cve': c['cve'], 'ecosystem': e, 'rank': c['rank'], 'labeller1': lab, 'labeller2': lab2})
            elif not site_agrees(lab['entry'], lab2.get('entry')):
                rec['outcome'] = 'labellers disagree: site'
                disagree.append({'cve': c['cve'], 'ecosystem': e, 'rank': c['rank'], 'labeller1': lab, 'labeller2': lab2})
            elif cls[lab['entry']['class']] >= cap:
                rec['outcome'] = f"class cap reached ({lab['entry']['class']})"
            else:
                rec['outcome'] = 'scored'
                cls[lab['entry']['class']] += 1
                got[e] += 1
                scored.append(lab['entry'])
            trail.append(rec)
    if missing:
        print('labels missing for:', json.dumps(missing), file=sys.stderr)
        print(json.dumps({'have': dict(got), 'need': quota}), file=sys.stderr)
        sys.exit(2)
    out = d / f'stage{a.stage}'
    out.mkdir(exist_ok=True)
    dump = lambda name, entries: (out / name).write_text(yaml.safe_dump(
        {'corpus': f'heldout-h1-stage{a.stage}-{name.split(".")[0]}', 'entries': entries},
        sort_keys=False, width=1000, allow_unicode=True))
    dump('heldout.yaml', scored)
    dump('out_of_scope.yaml', oos)
    (out / 'disagreements.json').write_text(json.dumps(disagree, indent=1))
    # agreement over every candidate labelled twice (not only the ranks consumed)
    cat = lambda l: 'reject' if l['status'] != 'accept' else ('in' if l.get('sast_detectable') else 'out')
    both = sorted(set(labels) & set(labels2))
    tab = collections.Counter((cat(labels[k]), cat(labels2[k])) for k in both)
    n = len(both)
    po = sum(v for (x, y), v in tab.items() if x == y) / n
    pe = sum((sum(v for (x, _), v in tab.items() if x == c) / n) * (sum(v for (_, y), v in tab.items() if y == c) / n)
             for c in ('reject', 'in', 'out'))
    agreement = {'n': n, 'table': {f'{x}/{y}': v for (x, y), v in sorted(tab.items())},
                 'raw_agreement': round(po, 3), 'cohen_kappa': round((po - pe) / (1 - pe), 3)}
    outcomes = collections.Counter(r['outcome'].split(':')[0].split(' (')[0] for r in trail)
    (out / 'funnel.json').write_text(json.dumps({
        'stage': a.stage, 'quota': quota, 'class_cap': cap, 'scored_per_ecosystem': dict(got),
        'scored_per_class': dict(cls), 'ranks_consumed': {e: pos[e] for e in QUOTA},
        'outcomes': dict(outcomes), 'labeller_agreement': agreement, 'trail': trail}, indent=1))
    print(json.dumps({'scored': len(scored), 'out_of_scope': len(oos), 'outcomes': dict(outcomes), 'agreement': agreement,
                      'per_class': dict(cls)}, indent=1))


if __name__ == '__main__':
    main()
