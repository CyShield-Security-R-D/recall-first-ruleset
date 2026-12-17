#!/usr/bin/env python3
"""Held-out H1 labelling helper: fetch one candidate's fix commit and its parent.

    heldout_fetch.py CVE-2024-12345

Looks the CVE up in heldout/h1/order.*.jsonl, fetches the fix commit with one level of
history (blobless) into heldout/h1/work/<CVE>/repo, and prints: repo dir, fix sha, parent
sha(s), the files changed with their status, and which of them are in a scanned language.
It runs no scanner. Read code afterwards with, e.g.
    git -C <dir> show <fix> -- <path>            # the patch for one file
    git -C <dir> show <parent>:<path> | sed -n '100,140p'   # the file AT THE VULNERABLE COMMIT
"""
import glob, json, pathlib, subprocess, sys

H1 = pathlib.Path('/home/user/vygl_evaluation/heldout/h1')
GIT = ['git', '-c', 'http.proxy=', '-c', 'https.proxy=', '-c', 'core.askpass=true']
EXTS = {'.py', '.php', '.js', '.jsx', '.mjs', '.cjs', '.ts', '.tsx', '.mts', '.cts', '.java', '.go',
        '.rb', '.cs', '.c', '.h', '.cpp', '.cc', '.cxx', '.hpp', '.sol', '.kt', '.kts', '.rs',
        '.scala', '.swift'}


def run(cmd, timeout=600):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, (p.stdout or ''), (p.stderr or '')


def main():
    cve = sys.argv[1]
    cand = None
    for f in glob.glob(str(H1 / 'order.*.jsonl')):
        for l in open(f):
            d = json.loads(l)
            if d['cve'] == cve:
                cand = d
    if not cand:
        sys.exit(f'{cve}: not in the ordered lists')
    d = H1 / 'work' / cve / 'repo'
    sha = cand['fix_commit']
    if not (d / '.git').is_dir():
        d.mkdir(parents=True, exist_ok=True)
        run(GIT + ['init', '-q', str(d)])
        run(GIT + ['-C', str(d), 'remote', 'add', 'origin', cand['repo']])
    rc, _, err = run(GIT + ['-C', str(d), 'cat-file', '-e', sha + '^{commit}'])
    if rc != 0:
        rc, _, err = run(GIT + ['-C', str(d), 'fetch', '-q', '--depth', '2', '--filter=blob:none', 'origin', sha])
        if rc != 0:
            print(json.dumps({'cve': cve, 'fetch': 'FAILED', 'repo': cand['repo'], 'fix_commit': sha,
                              'error': err.strip()[-300:]}, indent=1))
            sys.exit(1)
    _, parents, _ = run(GIT + ['-C', str(d), 'log', '-1', '--format=%P', sha])
    parents = parents.split()
    _, subject, _ = run(GIT + ['-C', str(d), 'log', '-1', '--format=%s', sha])
    files = []
    if parents:
        _, ns, _ = run(GIT + ['-C', str(d), 'diff', '--name-status', parents[0], sha])
        for line in ns.splitlines():
            parts = line.split('\t')
            path = parts[-1]
            files.append({'status': parts[0], 'path': path, 'old_path': parts[1] if len(parts) > 2 else path,
                          'scanned_language': pathlib.Path(path).suffix.lower() in EXTS})
    print(json.dumps({'cve': cve, 'ecosystem': cand['ecosystem'], 'rank': cand['rank'], 'repo': cand['repo'],
                      'dir': str(d), 'fix_commit': sha, 'parents': parents, 'subject': subject.strip(),
                      'advisory_cwes': cand['cwes'], 'advisory_summary': cand['summary'],
                      'files_changed': len(files),
                      'files': files[:80]}, indent=1))


if __name__ == '__main__':
    main()
