#!/usr/bin/env python3
"""Precision-audit gate: measure one or more EDITED rule files against their pristine version.

    audit_gate.py rules/<lang>/<pack>/<name>.yaml [more.yaml ...] [--no-cve] [--out FILE]

Paths are relative to the working clone (work/vygl-rules). For each rule file it reports

  fixture   semgrep --test on the rule + its paired fixture(s)            (must pass)
  repos     pristine vs edited rule, production engine flags, on every file of the
            11 development repos where the PRISTINE 0.4.x rule fired:
              protected = site the verifier judged true_positive/uncertain, or within
                          +/-6 lines of one of the 44 hand-confirmed issues  (must not drop)
              noise     = every other site                                   (should drop)
  cve       pristine vs edited rule on the real-CVE corpus files of that language
            (benchmark/rule_parity.py): added / removed findings

`pass` is true when the fixture passes, no protected site is lost and no finding is
removed from the vulnerable tree of a CVE that the baseline credits this rule with
detecting (out/audit/cve_rule_evidence.json). Removed findings on other vulnerable
trees are listed but do not fail the gate: the rule was not the detector there. Everything is measured in this run; nothing is cached.
Development-set evidence only: a pass here is not a held-out result.
"""
import argparse, collections, json, os, pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path('/home/user/vygl_evaluation')
CLONE = ROOT / 'work/vygl-rules'
BASE = 'upstream-main'
OG = str(ROOT / 'bin/opengrep')
SG = str(ROOT / '.venv/bin/semgrep')
PY = str(ROOT / '.venv/bin/python')
ENV = dict(os.environ, PATH=f"{ROOT/'bin'}:{ROOT/'.venv/bin'}:{os.environ['PATH']}")
MAX_FILES = 300
try:
    CVE_DETECTED = {r['rule']: set(r['detected']) for r in
                    json.loads((ROOT / 'out/audit/cve_rule_evidence.json').read_text())}
except Exception:
    CVE_DETECTED = {}


def load_evidence():
    f = json.loads((ROOT / 'out/v040_repo_findings.json').read_text())
    v = json.loads((ROOT / 'out/v040_repo_verdicts.json').read_text())
    issues = json.loads((ROOT / 'adjudication/confirmed_issues_corrected.json').read_text())
    iss = collections.defaultdict(list)
    for i in issues:
        iss[(i['repo'], i['file'])].append(int(i['line']))
    ev = collections.defaultdict(list)
    for a, b in zip(f, v):
        key = (a['_repo'], a['file_path'])
        near = any(a['start_line'] - 6 <= ln <= a['end_line'] + 6 for ln in iss.get(key, []))
        prot = near or b.get('verdict') in ('true_positive', 'uncertain')
        ev[a['rule_id_external']].append((a['_repo'], a['file_path'], a['start_line'], prot))
    return ev


def rule_id(path):
    m = re.search(r'^\s*-\s*id:\s*(\S+)', pathlib.Path(path).read_text(), re.M)
    return m.group(1) if m else None


def scan(rule_file, targets):
    """-> set of (path, start_line) or None on engine failure."""
    if not targets:
        return set()
    r = subprocess.run([OG, 'scan', '--json', '--taint-intrafile', '--no-strict', '--no-git-ignore',
                        '--timeout', '60', '--jobs', '2', '-f', str(rule_file)] + targets,
                       capture_output=True, text=True, timeout=3000, env=ENV)
    try:
        return {(x['path'], x['start']['line']) for x in json.loads(r.stdout)['results']}
    except Exception:
        return None


def fixture_test(rel, new_file):
    stem = new_file.with_suffix('')
    fx = [p for p in new_file.parent.glob(stem.name + '.*') if p.suffix != '.yaml']
    if not fx:
        return {'ok': False, 'detail': 'no paired fixture'}
    with tempfile.TemporaryDirectory() as td:
        shutil.copy(new_file, td)
        for p in fx:
            shutil.copy(p, td)
        r = subprocess.run([SG, '--test', '--strict', '--metrics', 'off', '--disable-version-check',
                            '--config', td, td], capture_output=True, text=True, timeout=900, env=ENV)
        blob = re.sub(r'\x1b\[[0-9;]*m', '', r.stdout + r.stderr)
        ok = r.returncode == 0 and ('All tests passed' in blob or re.search(r'\b1/1\b', blob) is not None)
        return {'ok': bool(ok), 'detail': '' if ok else blob[-1200:]}


def gate(rel, ev, with_cve):
    new_file = CLONE / rel
    out = {'file': rel, 'rule': rule_id(new_file)}
    old = subprocess.run(['git', '-C', str(CLONE), 'show', f'{BASE}:{rel}'], capture_output=True, text=True)
    out['fixture'] = fixture_test(rel, new_file)
    if old.returncode != 0:
        out['new_rule'] = True
        out['pass'] = out['fixture']['ok']
        return out
    with tempfile.TemporaryDirectory() as td:
        before_dir = pathlib.Path(td) / 'before'
        before_dir.mkdir()
        old_file = before_dir / new_file.name
        old_file.write_text(old.stdout)
        sites = ev.get(out['rule'], [])
        files = sorted({(r, f) for r, f, _, _ in sites})
        truncated = len(files) > MAX_FILES
        # always keep every file holding a protected site; fill the rest in order
        keep = {(r, f) for r, f, _, p in sites if p}
        for rf in files:
            if len(keep) >= MAX_FILES:
                break
            keep.add(rf)
        targets = [str(ROOT / 'corpus' / r / f) for r, f in sorted(keep) if (ROOT / 'corpus' / r / f).is_file()]
        b, a = scan(old_file, targets), scan(new_file, targets)
        rep = {'files_scanned': len(targets), 'files_with_evidence': len(files), 'truncated': truncated}
        if b is None or a is None:
            rep['error'] = 'engine failed to load or run the rule (%s)' % ('pristine' if b is None else 'edited')
        else:
            prot = {(str(ROOT / 'corpus' / r / f), ln) for r, f, ln, p in sites if p}
            rep.update(before=len(b), after=len(a),
                       noise_before=len(b - prot), noise_after=len(a - prot),
                       protected_before=len(b & prot), protected_after=len(a & prot),
                       protected_lost=sorted(f"{p.replace(str(ROOT)+'/corpus/', '')}:{ln}" for p, ln in (b & prot) - a),
                       new_sites=sorted(f"{p.replace(str(ROOT)+'/corpus/', '')}:{ln}" for p, ln in a - b)[:20])
        out['repos'] = rep
        if with_cve and (CLONE / 'vendor/cve').is_dir():
            pj = pathlib.Path(td) / 'parity.json'
            subprocess.run([PY, 'benchmark/rule_parity.py', '--before', str(before_dir), '--after', str(new_file),
                            '--cve', '--engine', 'opengrep', '--out', str(pj)],
                           capture_output=True, text=True, cwd=CLONE, env=ENV, timeout=3000)
            try:
                per = next(iter(json.loads(pj.read_text())['engines'].values())).get('cve', {})
                removed = per.get('removed', [])
                out['cve'] = {'before': per.get('before'), 'after': per.get('after'),
                              'removed_on_vuln_tree': [x[1:3] for x in removed if '/vuln/' in x[1]],
                              'removed_on_fix_tree': [x[1:3] for x in removed if '/fix/' in x[1]],
                              'added': [x[1:3] for x in per.get('added', [])][:20],
                              'unresolved': len(per.get('unresolved', []))}
            except Exception as e:
                out['cve'] = {'error': str(e)[:200]}
    r, c = out.get('repos', {}), out.get('cve', {})
    credited = CVE_DETECTED.get(out['rule'], set())
    at_risk = sorted({m.group(1) for p, _ in c.get('removed_on_vuln_tree', [])
                      for m in [re.search(r'vendor/cve/([^/]+)/', p)] if m and m.group(1) in credited})
    if 'error' not in c and c:
        c['credited_detections_at_risk'] = at_risk
    out['pass'] = bool(out['fixture']['ok'] and 'error' not in r and not r.get('protected_lost')
                       and not at_risk)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rules', nargs='+')
    ap.add_argument('--no-cve', action='store_true')
    ap.add_argument('--out')
    a = ap.parse_args()
    ev = load_evidence()
    res = [gate(os.path.relpath(os.path.abspath(os.path.join(CLONE, r)) if not os.path.isabs(r) else r, CLONE),
                ev, not a.no_cve) for r in a.rules]
    blob = json.dumps(res, indent=1)
    if a.out:
        pathlib.Path(a.out).write_text(blob)
    print(blob)


if __name__ == '__main__':
    main()
