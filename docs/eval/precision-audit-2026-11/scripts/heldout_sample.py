#!/usr/bin/env python3
"""Held-out tier H1: draw the ordered candidate lists from the OSV advisory pool.

    heldout_sample.py --seed 20261120 --out heldout/h1

Deterministic: same pool file + same seed -> byte-identical output. It reads advisory
metadata only (id, ecosystem, CWE tags, fix-commit reference); it never opens project
code and never sees any scanner output.

Pool        cvebench/candidates.jsonl (16,406 OSV advisories with fix commits, harvested
            8 Sep 2026).
Kept        advisories with a CVE id and exactly one fix commit (the scorer needs one
            vulnerable/fixed pair).
Excluded    every CVE id and every repository of the development CVE corpus
            (benchmark/groundtruth/cve/*.yaml); every repository touched by the
            Sep 2026 pilot (cvebench/pilot.jsonl, results.jsonl), because both rulesets
            were scanned on those.
Order       per ecosystem, a seeded shuffle; then one advisory per repository (the first
            in shuffled order). No CWE filter: whether a case is in scope for pattern
            SAST is decided later, from the fix diff, by a labeller blind to tool output.

Outputs     <out>/order.<ecosystem>.jsonl   full ordered list, rank starting at 1
            <out>/draw.json                 seed, pool sha256, counts, exclusions, quotas
Acceptance (which ranks become the n=64 sample) is NOT done here: see heldout_accept.py.
"""
import argparse, collections, glob, hashlib, json, pathlib, random
import yaml

ROOT = pathlib.Path('/home/user/vygl_evaluation')
POOL = ROOT / 'cvebench/candidates.jsonl'
DEV_GT = ROOT / 'work/vygl-rules/benchmark/groundtruth/cve'
# Stage-1 quota per ecosystem (sum 64). Stage k uses k times these numbers.
QUOTA = {'npm': 12, 'PyPI': 12, 'Maven': 10, 'Go': 10, 'Packagist': 8,
         'RubyGems': 4, 'NuGet': 4, 'crates.io': 4}


def norm_repo(s):
    s = s.lower().strip().rstrip('/')
    for p in ('https://github.com/', 'http://github.com/', 'git@github.com:'):
        if s.startswith(p):
            s = s[len(p):]
    return s.removesuffix('.git')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--seed', type=int, required=True)
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    out = pathlib.Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    dev_ids, dev_repos = set(), set()
    for f in sorted(glob.glob(str(DEV_GT / '*.yaml'))):
        for e in (yaml.safe_load(open(f)) or {}).get('entries', []):
            dev_ids.add(e['id'])
            dev_repos.add(norm_repo(e['repo']))
    pilot_repos = set()
    for name in ('pilot.jsonl', 'results.jsonl'):
        for l in open(ROOT / 'cvebench' / name):
            d = json.loads(l)
            if d.get('repo'):
                pilot_repos.add(norm_repo(d['repo']))
            for fx in d.get('fixes') or []:
                pilot_repos.add(norm_repo(fx.split('@')[0]))

    raw = POOL.read_bytes()
    rows = [json.loads(l) for l in raw.decode().splitlines() if l.strip()]
    funnel = collections.OrderedDict(pool=len(rows))
    rows = [r for r in rows if r.get('cve')]
    funnel['has_cve_id'] = len(rows)
    rows = [r for r in rows if len(r.get('fixes') or []) == 1 and '@' in r['fixes'][0]]
    funnel['single_fix_commit'] = len(rows)
    rows = [r for r in rows if r['ecosystem'] in QUOTA]
    funnel['covered_ecosystem'] = len(rows)
    rows = [r for r in rows if r['cve'] not in dev_ids]
    funnel['not_a_dev_cve'] = len(rows)
    rows = [r for r in rows if norm_repo(r['fixes'][0].split('@')[0]) not in dev_repos]
    funnel['repo_not_in_dev_corpus'] = len(rows)
    rows = [r for r in rows if norm_repo(r['fixes'][0].split('@')[0]) not in pilot_repos]
    funnel['repo_not_in_pilot'] = len(rows)
    # one row per CVE id (an advisory can be listed under two ecosystems): keep the
    # first by (cve, osv) so the choice does not depend on file order
    seen, uniq = set(), []
    for r in sorted(rows, key=lambda r: (r['cve'], r['osv'])):
        if r['cve'] not in seen:
            seen.add(r['cve'])
            uniq.append(r)
    funnel['unique_cve'] = len(uniq)

    per_eco, counts = collections.defaultdict(list), {}
    for r in uniq:
        per_eco[r['ecosystem']].append(r)
    used_repos = set()
    for eco in QUOTA:  # fixed ecosystem order, so cross-ecosystem repo ties are deterministic
        lst = sorted(per_eco[eco], key=lambda r: r['cve'])
        random.Random(f'{a.seed}:{eco}').shuffle(lst)
        kept = []
        for r in lst:
            repo = norm_repo(r['fixes'][0].split('@')[0])
            if repo in used_repos:
                continue
            used_repos.add(repo)
            kept.append(r)
        counts[eco] = len(kept)
        with open(out / f'order.{eco}.jsonl', 'w') as fh:
            for i, r in enumerate(kept, 1):
                repo, sha = r['fixes'][0].split('@')
                fh.write(json.dumps({'rank': i, 'ecosystem': eco, 'cve': r['cve'], 'osv': r['osv'],
                                     'repo': 'https://github.com/' + repo, 'fix_commit': sha,
                                     'cwes': r.get('cwes') or [], 'severity': r.get('severity'),
                                     'summary': r.get('summary')}) + '\n')
    funnel['one_per_repository'] = sum(counts.values())
    (out / 'draw.json').write_text(json.dumps({
        'seed': a.seed, 'pool': str(POOL.relative_to(ROOT)),
        'pool_sha256': hashlib.sha256(raw).hexdigest(),
        'dev_cve_ids_excluded': len(dev_ids), 'dev_repos_excluded': len(dev_repos),
        'pilot_repos_excluded': len(pilot_repos),
        'funnel': funnel, 'ordered_list_length': counts, 'stage1_quota': QUOTA,
        'order_sha256': {eco: hashlib.sha256((out / f'order.{eco}.jsonl').read_bytes()).hexdigest()
                         for eco in QUOTA}}, indent=1))
    print(json.dumps({'funnel': funnel, 'lists': counts}, indent=1))


if __name__ == '__main__':
    main()
