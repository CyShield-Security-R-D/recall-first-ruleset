#!/usr/bin/env python3
"""Scorer-vs-production parity gate.

    scorer_parity.py <corpus> <side>      corpus: heldout | dev ; side: A | B | C | G

Why: the CVE scorer scans each target with a per-language rule set; in production the
whole ruleset runs over the file and the engine itself decides which rules apply. On 22 Nov
2026 the two differed (TypeScript targets did not get the JavaScript rules) and every
ruleset was under-scored. This gate checks, for one completed run, that scanning every
scored file the production way gives the same case outcomes as the run record.

How: takes the run's evidence (the findings the scorer saw per file), rescans the same
files with the ruleset's FULL rule set and the scorer's own engine options, rebuilds the
evidence with those findings, re-runs the scorer's own decide(), and compares detection,
discrimination and fixed-site outcome case by case. Any changed outcome is a FAIL.
Raw finding differences that change no outcome are reported but do not fail the gate.
Output: out/parity/<corpus>-<side>.json"""
import gzip, json, os, pathlib, subprocess, sys, collections, tempfile
R = pathlib.Path('/home/user/vygl_evaluation')
sys.path.insert(0, str(R / 'work/vygl-rules'))  # scorer with the TypeScript correction
from vygl_rules.eval import cve  # noqa: E402
from vygl_rules import engine as E  # noqa: E402
os.environ['PATH'] = f"{R/'bin'}:{R/'.venv/bin'}:{os.environ['PATH']}"  # the engine module looks it up here
ENV = dict(os.environ)
SG = R / 'work/vygl-rules/vendor/semgrep-rules'
GL = R / 'rulesets-ext/gitlab-by-lang'
RUNS = {
    ('heldout', 'A'): (['out/final-tsfix/heldout-A', 'out/final-h2/heldout2-A'], 'vygl', 'opengrep', [R / 'out/parity/rules-A/rules']),
    ('heldout', 'B'): (['out/final-tsfix/heldout-B', 'out/final-h2/heldout2-B'], 'vygl', 'opengrep', [R / 'out/parity/rules-B/rules']),
    ('heldout', 'C'): (['out/final-tsfix/heldout-B', 'out/final-h2/heldout2-B'], 'semgrep-rules', 'semgrep', None),
    ('heldout', 'G'): (['out/gitlab/heldout'], 'gitlab-sast-rules', 'semgrep', None),
    ('dev', 'A'): (['out/final-tsfix/dev-cve-A'], 'vygl', 'opengrep', [R / 'out/parity/rules-A/rules']),
    ('dev', 'B'): (['out/final-tsfix/dev-cve-B'], 'vygl', 'opengrep', [R / 'out/parity/rules-B/rules']),
    ('dev', 'C'): (['out/final-tsfix/dev-cve-B'], 'semgrep-rules', 'semgrep', None),
    ('dev', 'G'): (['out/gitlab/dev'], 'gitlab-sast-rules', 'semgrep', None),
}
if os.environ.get('PARITY_V3'):
    V = R / 'out/final-v3'; tag = os.environ.get('PARITY_V3')
    RUNS = {(c, k): ([str(V / f'{c}-{k}-{tag}')], RUNS[(c, k)][1], RUNS[(c, k)][2], RUNS[(c, k)][3]) for (c, k) in RUNS}
ROOTS = {'heldout': R / 'heldout/h1/vendor_cve', 'dev': R / 'work/vygl-rules/vendor/cve'}


def valid_dirs(root, engine):
    """Every rule directory under root that the engine loads (a production scan cannot
    include a directory that fails to load)."""
    ok = []
    for d in sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith('.')):
        if not any(d.rglob('*.y*ml')):
            continue
        r = subprocess.run([engine, '--validate', '--metrics', 'off', '--disable-version-check', '--config', str(d)],
                           capture_output=True, text=True, env=ENV)
        if 'Configuration is valid' in (r.stdout + r.stderr):
            ok.append(d)
    return ok


def production_scan(engine_name, configs, targets):
    eng = E.identify_engine(engine_name)
    opts = E.ScanOptions(rule_timeout=30, max_target_bytes=1_000_000)
    out, errors = collections.defaultdict(list), []
    targets = sorted(set(targets))
    for i in range(0, len(targets), 150):
        chunk = targets[i:i + 150]
        cmd = [eng.path] + opts.argv(eng)
        for c in configs:
            cmd += ['--config', str(c)]
        p = subprocess.run(cmd + chunk, capture_output=True, text=True, env=ENV, timeout=7200)
        try:
            d = json.loads(p.stdout)
        except json.JSONDecodeError:
            errors.append(f'chunk {i}: engine output not JSON (exit {p.returncode}): {p.stderr[-300:]}')
            continue
        for r in d.get('results', []):
            out[os.path.abspath(r['path'])].append(cve.slim(r))
        for e in d.get('errors', []):
            errors.append(str(e.get('message', ''))[:200])
    return out, errors


def main():
    corpus, side = sys.argv[1], sys.argv[2]
    dirs, sname, engine, configs = RUNS[(corpus, side)]
    if configs is None:
        configs = valid_dirs(SG if side == 'C' else GL, 'semgrep')
    root = ROOTS[corpus]
    cases = []
    for d in dirs:
        for l in gzip.open(R / d / f'evidence.{sname}.jsonl.gz', 'rt'):
            c = json.loads(l)
            if c.get('eligible', True):
                cases.append(c)
    targets = []
    for c in cases:
        for s in c['sites']:
            if not s.get('lines'):
                continue
            targets.append(str(root / c['id'] / 'vuln' / s['path']))
            targets.append(str(root / c['id'] / 'fix' / (s.get('fix_path') or s['path'])))
    targets = [t for t in targets if os.path.isfile(t)]
    prod, errors = production_scan(engine, configs, targets)
    cfg = cve.ScoreConfig(window=3, security_only=(sname != 'vygl'))
    diffs, raw_diff_files, tot = [], 0, collections.Counter()
    for c in cases:
        a = cve.decide(c, cfg)
        c2 = json.loads(json.dumps(c))
        for s in c2['sites']:
            for sd, rel in (('vuln', s['path']), ('fix', s.get('fix_path') or s['path'])):
                p = str(root / c['id'] / sd / rel)
                if os.path.isfile(p) and s[sd].get('findings') is not None:
                    new = prod.get(os.path.abspath(p), [])
                    key = lambda xs: sorted({(x['rule'].split('.')[-1], x['start']) for x in xs if (x.get('security') or sname == 'vygl')})
                    if key(new) != key(s[sd]['findings']):
                        raw_diff_files += 1
                    s[sd]['findings'] = new
        b = cve.decide(c2, cfg)
        for o, k in ((a, 'scorer'), (b, 'production')):
            tot[(k, 'TP')] += o['detection'] == 'detected'
            tot[(k, 'FP')] += o.get('site_negative') == 'flagged'
        da = (a['detection'], a['discrimination'], a.get('site_negative'))
        db = (b['detection'], b['discrimination'], b.get('site_negative'))
        if da != db:
            diffs.append({'id': c['id'], 'scorer': da, 'production': db})
    # confirm each difference with a one-file-at-a-time production scan (a large batch
    # can hit per-rule timeouts that a production scan of the project would not)
    confirmed = []
    for dd in diffs:
        c = next(x for x in cases if x['id'] == dd['id'])
        files = [str(root / c['id'] / sd / rel) for s in c['sites'] if s.get('lines')
                 for sd, rel in (('vuln', s['path']), ('fix', s.get('fix_path') or s['path']))]
        single = {}
        for f in files:
            if os.path.isfile(f):
                one, _e = production_scan(engine, configs, [f])
                single.update(one)
        c3 = json.loads(json.dumps(c))
        for s in c3['sites']:
            for sd, rel in (('vuln', s['path']), ('fix', s.get('fix_path') or s['path'])):
                f = os.path.abspath(str(root / c['id'] / sd / rel))
                if os.path.isfile(f) and s[sd].get('findings') is not None:
                    s[sd]['findings'] = single.get(f, [])
        o = cve.decide(c3, cfg)
        dd['production_single_file'] = (o['detection'], o['discrimination'], o.get('site_negative'))
        if dd['production_single_file'] != tuple(dd['scorer']):
            confirmed.append(dd)
    res = {'corpus': corpus, 'side': side, 'ruleset': sname, 'engine': engine,
           'configs': [str(x) for x in configs], 'cases': len(cases), 'files_scanned': len(set(targets)),
           'files_with_raw_finding_differences': raw_diff_files,
           'scorer': {'TP': tot[('scorer', 'TP')], 'FP': tot[('scorer', 'FP')]},
           'production': {'TP': tot[('production', 'TP')], 'FP': tot[('production', 'FP')]},
           'outcome_differences': diffs, 'confirmed_differences': confirmed, 'engine_errors': errors[:50], 'pass': not confirmed}
    d = R / 'out/parity'; d.mkdir(exist_ok=True)
    (d / f'{corpus}-{side}.json').write_text(json.dumps(res, indent=1))
    print(('PASS' if res['pass'] else 'FAIL'), corpus, side, sname, f"cases {len(cases)} files {res['files_scanned']}",
          f"TP/FP scorer {res['scorer']['TP']}/{res['scorer']['FP']} production {res['production']['TP']}/{res['production']['FP']}",
          f"outcome differences {len(diffs)} (confirmed one file at a time: {len(confirmed)}), files with raw finding differences {raw_diff_files}, engine errors {len(errors)}")


if __name__ == '__main__':
    main()
