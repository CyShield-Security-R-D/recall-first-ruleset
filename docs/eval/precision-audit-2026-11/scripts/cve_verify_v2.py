#!/usr/bin/env python3
"""LLM verifier on the CVE benchmark, scorer v2.

    cve_verify_v2.py emit  <tag>     -> out/cve-verify/<tag>.findings.json
    cve_verify_v2.py score <tag>     <- out/cve-verify/<tag>.verdicts.json

emit   Takes the run record's evidence and extracts the findings that can decide the
       site-level matrix: right-family findings at the annotated lines on the vulnerable
       side, and right-family findings anywhere in the fixed file (the scorer uses those at
       the image of the site). Each needed file is rescanned with exactly the rules that
       produced those findings, to recover the full engine result (message, data-flow
       trace) the production verifier receives; the result is converted with the
       e2e-harness's own result_to_finding. A finding the rescan does not reproduce is
       emitted from the evidence alone (no trace) and counted.
score  Re-runs the scorer's own decide() on the evidence after removing the findings the
       verifier rejected. Two policies: `drop_fp` (production: a finding is cleared only on
       a false_positive verdict) and `tp_only` (kept only on a true_positive verdict).
"""
import gzip, json, math, os, pathlib, re, subprocess, sys, collections
from concurrent.futures import ThreadPoolExecutor

R = pathlib.Path('/home/user/vygl_evaluation')
sys.path.insert(0, str(R / 'work/vygl-rules'))  # library-sinks: scorer with the TypeScript correction
sys.path.insert(1, '/home/user/vygl_evaluation/work/vygl-research/e2e-harness')
from vygl_rules.eval import cve  # noqa: E402
from scan.opengrep_scan import result_to_finding  # noqa: E402

ENV = dict(os.environ, PATH=f"{R/'bin'}:{R/'.venv/bin'}:{os.environ['PATH']}")
HELD, DEV = R / 'heldout/h1/vendor_cve', R / 'work/vygl-rules/vendor/cve'
SG = R / 'work/vygl-rules/vendor/semgrep-rules'
# tag: (run dirs, side, rules root, engine, corpus root)
TAGS = {
    'heldout-A': (['out/final-tsfix/heldout-A', 'out/final-h2/heldout2-A'], 'vygl', R / 'bench/A/dev/rules', 'opengrep', HELD),
    'heldout-B': (['out/final-tsfix/heldout-B', 'out/final-h2/heldout2-B'], 'vygl', R / 'bench/B/dev/rules', 'opengrep', HELD),
    'heldout-C': (['out/final-tsfix/heldout-B', 'out/final-h2/heldout2-B'], 'semgrep-rules', SG, 'semgrep', HELD),
    'dev-A': (['out/final-tsfix/dev-cve-A'], 'vygl', R / 'bench/A/dev/rules', 'opengrep', DEV),
    'dev-B': (['out/final-tsfix/dev-cve-B'], 'vygl', R / 'bench/B/dev/rules', 'opengrep', DEV),
    'dev-C': (['out/final-tsfix/dev-cve-B'], 'semgrep-rules', SG, 'semgrep', DEV),
    'heldout-G': (['out/gitlab/heldout'], 'gitlab-sast-rules', R / 'rulesets-ext/gitlab-by-lang', 'semgrep', HELD),
    'dev-G': (['out/gitlab/dev'], 'gitlab-sast-rules', R / 'rulesets-ext/gitlab-by-lang', 'semgrep', DEV),
}
OUT = pathlib.Path(os.environ.get('CVE_VERIFY_OUT', str(R / 'out/cve-verify')))
if os.environ.get('CVE_VERIFY_V3'):  # runs rescored with the generalised routing (2026-12-07)
    V3 = R / 'out/final-v3'; PR = R / 'out/parity'
    TAGS = {
        'heldout-A': ([str(V3 / 'heldout-A-r1')], 'vygl', PR / 'rules-A/rules', 'opengrep', HELD),
        'heldout-B': ([str(V3 / 'heldout-B-r1')], 'vygl', PR / 'rules-B/rules', 'opengrep', HELD),
        'heldout-C': ([str(V3 / 'heldout-C-r1')], 'semgrep-rules', SG, 'semgrep', HELD),
        'heldout-G': ([str(V3 / 'heldout-G-r1')], 'gitlab-sast-rules', R / 'rulesets-ext/gitlab-by-lang', 'semgrep', HELD),
        'dev-A': ([str(V3 / 'dev-A-r1')], 'vygl', PR / 'rules-A/rules', 'opengrep', DEV),
        'dev-B': ([str(V3 / 'dev-B-r1')], 'vygl', PR / 'rules-B/rules', 'opengrep', DEV),
        'dev-C': ([str(V3 / 'dev-C-r1')], 'semgrep-rules', SG, 'semgrep', DEV),
        'dev-G': ([str(V3 / 'dev-G-r1')], 'gitlab-sast-rules', R / 'rulesets-ext/gitlab-by-lang', 'semgrep', DEV),
    }


def cfg_for(side):
    return cve.ScoreConfig(window=3, security_only=(side != 'vygl'))


def cases_of(tag):
    dirs, side, *_ = TAGS[tag]
    out = []
    for d in dirs:
        for l in gzip.open(R / d / f'evidence.{side}.jsonl.gz', 'rt'):
            c = json.loads(l)
            if c.get('eligible', True):
                out.append(c)
    return out


def relevant(case, cfg):
    """yield (site index, side, finding) for findings that can decide the matrix"""
    fam = cve.family(case['cwe'])
    for i, s in enumerate(case['sites']):
        lines = s.get('lines') or []
        if not lines:
            continue
        for x in cve._keep(s['vuln'].get('findings') or [], cfg):
            if set(x['cwes']) & fam and cve._at_lines(x, lines, cfg):
                yield i, 'vuln', x
        for x in cve._keep(s['fix'].get('findings') or [], cfg):
            if set(x['cwes']) & fam:
                yield i, 'fix', x


def rule_index(root):
    idx = {}
    for p in root.rglob('*.y*ml'):
        try:
            for m in re.finditer(r'^\s*-\s*id:\s*([^\s#]+)', p.read_text(errors='replace'), re.M):
                idx.setdefault(m.group(1).strip('"\''), str(p))
        except OSError:
            pass
    return idx


def rule_file(rule, idx):
    parts = rule.split('.')
    for k in range(len(parts)):
        rid = '.'.join(parts[k:])
        if rid in idx:
            return rid, idx[rid]
    return None, None


def rescan(engine, files, target):
    if engine == 'opengrep':
        cmd = [str(R / 'bin/opengrep'), 'scan', '--json', '--taint-intrafile', '--dataflow-traces', '--no-strict',
               '--no-git-ignore', '--timeout', '60']
    else:
        cmd = [str(R / '.venv/bin/semgrep'), 'scan', '--json', '--dataflow-traces', '--metrics', 'off',
               '--disable-version-check', '--no-git-ignore', '--timeout', '60']
    for f in sorted(files):
        cmd += ['-f', f]
    try:
        p = subprocess.run(cmd + [target], capture_output=True, text=True, timeout=900, env=ENV)
        return json.loads(p.stdout).get('results', [])
    except Exception:
        return []


def emit(tag):
    dirs, side, root, engine, corpus = TAGS[tag]
    cfg = cfg_for(side)
    idx = rule_index(root)
    need = collections.defaultdict(lambda: {'rules': set(), 'items': []})
    for c in cases_of(tag):
        for i, sd, x in relevant(c, cfg):
            s = c['sites'][i]
            rel = s['path'] if sd == 'vuln' else (s.get('fix_path') or s['path'])
            tree = corpus / c['id'] / sd
            target = tree / rel
            rid, rf = rule_file(x['rule'], idx)
            key = (str(tree), str(target))
            if rf:
                need[key]['rules'].add(rf)
            need[key]['items'].append((c['id'], i, sd, rel, x, rid))
    print(f'{tag}: {sum(len(v["items"]) for v in need.values())} decision-relevant findings in {len(need)} files', flush=True)

    def work(kv):
        (tree, target), v = kv
        raw = rescan(engine, v['rules'], target) if v['rules'] and os.path.isfile(target) else []
        by = collections.defaultdict(list)
        for r in raw:
            by[(r.get('start', {}).get('line'))].append(r)
        out = []
        for cid, i, sd, rel, x, rid in v['items']:
            hit = next((r for r in by.get(x['start'], []) if rid and r.get('check_id', '').endswith(rid)), None)
            if hit:
                fin = result_to_finding(hit, tree)
                fin['_recovered'] = True
            else:
                fake = {'check_id': rid or x['rule'], 'path': target, 'start': {'line': x['start']}, 'end': {'line': x['end']},
                        'extra': {'message': '', 'severity': 'WARNING', 'metadata': {'cwe': [f'CWE-{n}' for n in x['cwes']]}}}
                fin = result_to_finding(fake, tree)
                fin['_recovered'] = False
            fin.update(_case=cid, _site=i, _side=sd, _rel=rel, _rule=x['rule'], _start=x['start'], _end=x['end'])
            out.append(fin)
        return out

    res = []
    with ThreadPoolExecutor(3) as ex:
        for n, part in enumerate(ex.map(work, sorted(need.items())), 1):
            res += part
            if n % 50 == 0:
                print(f'  rescanned {n}/{len(need)} files', flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f'{tag}.findings.json').write_text(json.dumps(res, indent=1))
    rec = sum(1 for f in res if f['_recovered'])
    print(f'{tag}: {len(res)} findings emitted, {rec} with full engine result, {len(res)-rec} from evidence only', flush=True)


def wilson(k, n, z=1.96):
    if not n:
        return [None, None]
    p = k / n; d = 1 + z*z/n; c = p + z*z/(2*n); h = z*math.sqrt(p*(1-p)/n + z*z/(4*n*n))
    return [round((c-h)/d, 4), round((c+h)/d, 4)]


def confusion(outs):
    det = lambda o: o['detection'] == 'detected'
    tp = sum(det(o) for o in outs); fn = sum(o['detection'] == 'not_detected' for o in outs)
    fp = sum(o.get('site_negative') == 'flagged' for o in outs); tn = sum(o.get('site_negative') == 'clean' for o in outs)
    prec = tp/(tp+fp) if tp+fp else None; rec = tp/(tp+fn) if tp+fn else None
    f1 = 2*prec*rec/(prec+rec) if prec and rec else None
    return dict(n=len(outs), TP=tp, FP=fp, FN=fn, TN=tn, precision=prec, precision_ci=wilson(tp, tp+fp), recall=rec,
                recall_ci=wilson(tp, tp+fn), f1=f1,
                credited=sum(det(o) and o['discrimination'] in ('discriminated', 'site_removed') for o in outs))


def score(tag):
    dirs, side, *_ = TAGS[tag]
    cfg = cfg_for(side)
    fins = json.loads((OUT / f'{tag}.findings.json').read_text())
    vers = json.loads((OUT / f'{tag}.verdicts.json').read_text())
    assert len(fins) == len(vers), (len(fins), len(vers))
    verdict = {}
    for f, v in zip(fins, vers):
        verdict[(f['_case'], f['_site'], f['_side'], f['_rule'], f['_start'])] = (v.get('verdict') if isinstance(v, dict) else None)
    dist = collections.Counter(verdict.values())
    result = {'tag': tag, 'findings_verified': len(fins), 'verdicts': {str(k): n for k, n in dist.items()},
              'by_side': {sd: dict(collections.Counter(v for k, v in verdict.items() if k[2] == sd)) for sd in ('vuln', 'fix')}}
    for policy in ('none', 'drop_fp', 'tp_only'):
        outs = []
        for c in cases_of(tag):
            c = json.loads(json.dumps(c))
            if policy != 'none':
                keep_set = {k for k, _ in ((k, None) for k in ())}
                for i, s in enumerate(c['sites']):
                    for sd in ('vuln', 'fix'):
                        kept = []
                        for x in s[sd].get('findings') or []:
                            v = verdict.get((c['id'], i, sd, x['rule'], x['start']), 'not_sent')
                            if v == 'not_sent':
                                kept.append(x)  # not decision-relevant; leave untouched
                            elif policy == 'drop_fp' and v != 'false_positive':
                                kept.append(x)
                            elif policy == 'tp_only' and v == 'true_positive':
                                kept.append(x)
                        s[sd]['findings'] = kept
            outs.append(cve.decide(c, cfg))
        result[policy] = confusion(outs)
        result.setdefault('_outcomes', {})[policy] = {o['id']: [o['detection'], o['discrimination'], o.get('site_negative')] for o in outs}
    (OUT / f'{tag}.score.json').write_text(json.dumps(result, indent=1))
    f = lambda x: ' n/a' if x is None else f'{100*x:5.1f}'
    print(f"\n{tag}: verified {len(fins)} findings; verdicts {dict(dist)}")
    for policy in ('none', 'drop_fp', 'tp_only'):
        c = result[policy]
        print(f"  {policy:8} TP {c['TP']:3} FP {c['FP']:3} FN {c['FN']:3} TN {c['TN']:3}  P {f(c['precision'])}  R {f(c['recall'])}  F1 {c['f1'] or 0:.3f}  credited {c['credited']}")


if __name__ == '__main__':
    {'emit': emit, 'score': score}[sys.argv[1]](sys.argv[2])
