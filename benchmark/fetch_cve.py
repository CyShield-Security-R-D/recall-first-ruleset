#!/usr/bin/env python3
"""Fetch the real-CVE corpus: each project at its vulnerable commit and at its fix.

Driven by the ground-truth YAMLs themselves (benchmark/groundtruth/cve/*.yaml) rather
than by hand-written shell, so the corpus on disk can never drift from what is scored.

Each entry needs two trees -- the parent of the fixing commit and the fix -- because
`score_cve.py` only credits a detection that fires before the fix AND is quiet after
it. Fetching is single-commit and blobless, so a 2 GB project costs a few MB:

    git init D && git -C D remote add origin URL
    git -C D fetch --depth 1 --filter=blob:none origin SHA && git -C D checkout FETCH_HEAD

Only the files the ground truth annotates are ever scanned, so a partial checkout is
enough; entries whose fetch fails are reported and skipped, never silently scored as
a miss (that would read as a recall failure when it is a network failure).

    python benchmark/fetch_cve.py                 # fetch everything not yet present
    python benchmark/fetch_cve.py --check         # report what is present/missing
    python benchmark/fetch_cve.py --only CVE-2024-1234
    python benchmark/fetch_cve.py --record        # (re)write acquisition records only

Every fetched tree gets an acquisition record (``vendor/cve/<id>/<tree>.acquisition.json``,
see vygl_rules/eval/acquisition.py) pinning the checked-out commit and, per annotated
path, its git blob id or the reason it is absent. The scorer credits an absent fix-side
file only when the record shows the fix commit deleted it; ``--consult-parent`` fetches
each fix commit's parent so deletions and renames can be told apart (network).
"""
from __future__ import annotations

import argparse
import glob
import os
import subprocess
import sys

import yaml

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, REPO)
from vygl_rules.eval import acquisition  # noqa: E402
GT = os.path.join(REPO, "benchmark", "groundtruth", "cve")
DEST = os.path.join(REPO, "vendor", "cve")


# This machine carries a global `http.proxy socks5h://127.0.0.1:1080` pointing at a
# proxy that is not running, which makes every `git fetch` fail with "Failed to connect
# to 127.0.0.1 port 1080". Neutralised per-invocation with `-c`, so the user's global
# config is read but never written -- no side effect outside this process.
GIT = ["git", "-c", "http.proxy=", "-c", "https.proxy=", "-c", "core.askpass=true"]


def run(cmd: list[str], timeout: int) -> tuple[bool, str]:
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return p.returncode == 0, (p.stderr or p.stdout or "").strip()[-300:]
    except (OSError, subprocess.SubprocessError) as e:
        return False, str(e)[:300]


def fetch(repo: str, sha: str, dest: str, want: list[str], timeout: int,
          required: bool = True) -> tuple[bool, str]:
    """Materialise ONLY the annotated files of one commit.

    `--filter=blob:none` alone is not enough: the checkout then faults in every blob of
    the tree, so a large project still costs hundreds of MB and minutes. Sparse checkout
    in non-cone mode restricts that to the handful of paths the ground truth annotates --
    which is also exactly the set `score_cve.py` scans, since the production engine is
    intrafile and cannot see the rest of the tree anyway.
    """
    if want and all(os.path.isfile(os.path.join(dest, w)) for w in want):
        return True, "cached"
    os.makedirs(dest, exist_ok=True)
    ok, err = run(GIT + ["init", "-q", dest], 60)
    if not ok:
        return False, f"init: {err}"
    run(GIT + ["-C", dest, "remote", "add", "origin", repo], 60)
    run(GIT + ["-C", dest, "config", "core.sparseCheckout", "true"], 60)
    run(GIT + ["-C", dest, "sparse-checkout", "set", "--no-cone"] + want, 60)
    ok, err = run(GIT + ["-C", dest, "fetch", "--depth", "1", "--filter=blob:none",
                         "origin", sha], timeout)
    if not ok:
        return False, f"fetch: {err}"
    ok, err = run(GIT + ["-C", dest, "checkout", "-q", "FETCH_HEAD"], timeout)
    if not ok:
        return False, f"checkout: {err}"
    got = [w for w in want if os.path.isfile(os.path.join(dest, w))]
    if not got:
        # the checkout succeeded, so the absence is real. In the FIX tree that means
        # the maintainer deleted the file -- a valid fix, and trivially "quiet after".
        # In the VULN tree it means the ground truth points at the wrong commit.
        if required:
            return False, "annotated file(s) absent at this commit"
        return True, "deleted by the fix"
    return True, f"ok {len(got)}/{len(want)}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", default=None)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--record", action="store_true",
                    help="only (re)write acquisition records for trees already on disk")
    ap.add_argument("--consult-parent", action="store_true",
                    help="fetch fix parents to classify absent fix-side paths (network)")
    args = ap.parse_args()

    entries = []
    for p in sorted(glob.glob(os.path.join(GT, "*.yaml"))):
        d = yaml.safe_load(open(p, encoding="utf-8")) or {}
        entries += (d.get("entries") or [])
    if args.only:
        entries = [e for e in entries if e["id"] == args.only]
    print(f"{len(entries)} CVE entries in ground truth")

    jobs = []
    for e in entries:
        # a fix that RENAMES the vulnerable file needs the post-rename path in the fix
        # tree, or sparse checkout materialises nothing and specificity silently passes
        want = [f["path"] for f in e.get("files", [])]
        want_fix = sorted({f.get("fix_path", f["path"]) for f in e.get("files", [])})
        for name, sha, paths in (("vuln", e["vuln_commit"], want),
                                 ("fix", e["fix_commit"], want_fix)):
            jobs.append((e["id"], name, e["repo"], sha,
                         os.path.join(DEST, e["id"], name), paths, name == "vuln"))

    if args.check:
        have = sum(1 for _i, _n, _r, _s, d, w, _q in jobs
                   if w and all(os.path.isfile(os.path.join(d, x)) for x in w))
        recs = sum(1 for _i, _n, _r, _s, d, _w, _q in jobs
                   if acquisition.load_record(d) is not None)
        print(f"{have}/{len(jobs)} trees present, {recs}/{len(jobs)} with acquisition records")
        return 0

    if args.record:
        return write_records(jobs, args.consult_parent, args.timeout)

    import concurrent.futures as cf
    results: dict[tuple[str, str], tuple[bool, str]] = {}
    with cf.ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(fetch, r, sha, d, w, args.timeout, req): (cid, n)
                for cid, n, r, sha, d, w, req in jobs}
        done = 0
        for fut in cf.as_completed(futs):
            cid, n = futs[fut]
            try:
                results[(cid, n)] = fut.result()
            except Exception as exc:  # noqa: BLE001 - reported per entry, never fatal
                results[(cid, n)] = (False, str(exc)[:120])
            done += 1
            if done % 20 == 0:
                print(f"  ... {done}/{len(jobs)} trees", flush=True)

    present = failed = missing = 0
    for e in entries:
        rv, rf = results.get((e["id"], "vuln")), results.get((e["id"], "fix"))
        if rv and rf and rv[0] and rf[0]:
            present += 1
        else:
            failed += 1
            print(f"  ! {e['id']:<20} vuln:{(rv or (0,'?'))[1][:60]} "
                  f"fix:{(rf or (0,'?'))[1][:60]}")
    print(f"\nready {present} · missing {missing} · failed {failed}")
    write_records(jobs, args.consult_parent, args.timeout)
    return 0


def write_records(jobs: list, consult_parent: bool, timeout: int) -> int:
    """Write an acquisition record next to every tree that exists on disk."""
    counts: dict[str, int] = {}
    for cid, name, repo, sha, dest, want, _req in jobs:
        if not os.path.isdir(dest):
            counts["no-tree"] = counts.get("no-tree", 0) + 1
            continue
        absent = [w for w in want if not os.path.isfile(os.path.join(dest, w))]
        rec = acquisition.build_record(cid, name, repo, sha, dest, want,
                                       consult_parent=consult_parent and bool(absent),
                                       timeout=timeout)
        acquisition.write_record(dest, rec)
        for info in rec["paths"].values():
            k = info["state"] + ("/" + info["reason"] if info.get("reason") else "")
            counts[k] = counts.get(k, 0) + 1
        if rec["errors"]:
            counts["tree-errors"] = counts.get("tree-errors", 0) + 1
            print(f"  ! {cid} {name}: {'; '.join(rec['errors'])}")
    print("acquisition records: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
