#!/usr/bin/env python3
"""Production snapshot scans -> the e2e-harness finding shape (same converter as the
earlier studies: scan.opengrep_scan.result_to_finding).

    prod_emit_findings.py vygl-A | vygl-B | semgrep
semgrep: only rules with metadata.category == security (as in the CVE scorer)."""
import json, os, pathlib, sys, glob
ROOT = pathlib.Path('/home/user/vygl_evaluation')
sys.path.insert(0, os.environ['VYGL_HARNESS'])  # the vygl-research e2e-harness directory
from scan.opengrep_scan import result_to_finding  # noqa: E402
key = sys.argv[1]
out, skipped = [], 0
for f in sorted(glob.glob(str(ROOT / 'out/prod' / key / '*.json'))):
    repo = pathlib.Path(f).stem
    src = str(ROOT / 'prod' / repo)
    try:
        res = json.loads(pathlib.Path(f).read_text()).get('results', [])
    except Exception:
        print('unreadable', f); continue
    for r in res:
        if '/.git/' in r.get('path', ''):
            continue
        if key in ('semgrep', 'gitlab') and ((r.get('extra') or {}).get('metadata') or {}).get('category') != 'security':
            skipped += 1; continue
        fin = result_to_finding(r, src)
        fin['_repo'] = repo
        fin['_abs_path'] = r.get('path')
        out.append(fin)
dest = ROOT / 'out/prod' / f'{key}.findings.json'
dest.write_text(json.dumps(out, indent=1))
print(f'{key}: {len(out)} findings -> {dest}  (non-security skipped: {skipped})')
