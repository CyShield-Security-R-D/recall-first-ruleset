"""Acquisition records for fetched CVE trees.

A scorer cannot tell "the fix deleted this file" from "the fetch never
materialised it" by looking at the filesystem. The historical scorer read both
as "quiet after the fix" and awarded specificity credit. An acquisition record,
written when a tree is fetched (or verified afterwards with ``--record``), pins:

* the commit actually checked out, compared with the one requested;
* for each annotated path: ``present`` with its git blob id, or ``absent`` with
  a reason -- ``deleted`` or ``renamed`` (from the fix commit's own diff),
  or ``absent-at-commit`` when the diff could not be consulted.

Only ``present`` with a matching blob, or ``absent`` with reason ``deleted``,
counts as verified. Everything else is unresolved.
"""
from __future__ import annotations

import datetime as _dt
import json
import os
import subprocess

from ..hashing import git_blob_id

RECORD_SCHEMA = "vygl.acquisition/1"

# See benchmark/fetch_cve.py: neutralise a machine-wide proxy per invocation.
GIT = ["git", "-c", "http.proxy=", "-c", "https.proxy=", "-c", "core.askpass=true"]


def record_path(tree_dir: str) -> str:
    return tree_dir.rstrip("/\\") + ".acquisition.json"


def _git(args: list[str], cwd: str, timeout: int = 120) -> tuple[bool, str]:
    try:
        p = subprocess.run(GIT + ["-C", cwd] + args, capture_output=True, text=True,
                           timeout=timeout)
        return p.returncode == 0, (p.stdout if p.returncode == 0 else p.stderr).strip()
    except (OSError, subprocess.SubprocessError) as e:
        return False, str(e)


def build_record(entry_id: str, tree: str, repo: str, commit: str, tree_dir: str,
                 paths: list[str], consult_parent: bool = False,
                 timeout: int = 300) -> dict:
    """Verify a fetched tree with git and return its acquisition record.

    ``consult_parent`` fetches the fix commit's parent (network) so an absent path
    can be classified as deleted vs renamed from the fix's own diff.
    """
    rec = {"schema": RECORD_SCHEMA, "entry": entry_id, "tree": tree, "repo": repo,
           "requested_commit": commit, "head_commit": None, "paths": {}, "errors": [],
           "verified_at": _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()}
    if not os.path.isdir(os.path.join(tree_dir, ".git")):
        rec["errors"].append("no git checkout at tree path")
        for p in paths:
            rec["paths"][p] = {"state": "unknown"}
        return rec
    ok, head = _git(["rev-parse", "HEAD"], tree_dir)
    rec["head_commit"] = head if ok else None
    if not ok or head != commit:
        rec["errors"].append(f"HEAD is {head!r}, expected {commit}")
    diff_status: dict[str, str] | None = None
    for p in paths:
        ok, out = _git(["ls-tree", "HEAD", "--", p], tree_dir)
        if not ok:
            rec["paths"][p] = {"state": "unknown", "error": out[:300]}
            continue
        if out:
            blob = out.split()[2]
            info = {"state": "present", "blob": blob}
            full = os.path.join(tree_dir, p)
            if os.path.isfile(full):
                with open(full, "rb") as f:
                    info["on_disk_matches"] = git_blob_id(f.read()) == blob
            else:
                info["on_disk_matches"] = False
            rec["paths"][p] = info
            continue
        info = {"state": "absent", "reason": "absent-at-commit"}
        if tree == "fix":
            if diff_status is None and consult_parent:
                diff_status = _fix_diff(tree_dir, commit, timeout)
                if not diff_status:
                    rec["errors"].append("fix commit's parent diff unavailable; absent "
                                         "paths stay unclassified")
            if diff_status:
                st = diff_status.get(p)
                if st and st.startswith("D"):
                    info["reason"] = "deleted"
                elif st and st.startswith("R"):
                    info["reason"] = "renamed"
                    info["renamed_to"] = st.split("\t", 1)[1] if "\t" in st else None
        rec["paths"][p] = info
    return rec


def _fix_diff(tree_dir: str, commit: str, timeout: int) -> dict[str, str]:
    """{old path: 'D' | 'R<score>\\t<new path>'} for the fix commit vs its parent."""
    ok, _ = _git(["fetch", "-q", "--depth", "2", "--filter=blob:none", "origin", commit],
                 tree_dir, timeout)
    if not ok:
        return {}
    ok, out = _git(["diff", "--name-status", "-M", f"{commit}~1", commit], tree_dir, timeout)
    if not ok:
        return {}
    status = {}
    for line in out.splitlines():
        parts = line.split("\t")
        if not parts:
            continue
        code = parts[0]
        if code.startswith("D") and len(parts) >= 2:
            status[parts[1]] = "D"
        elif code.startswith("R") and len(parts) >= 3:
            status[parts[1]] = f"{code}\t{parts[2]}"
    return status


def write_record(tree_dir: str, rec: dict) -> None:
    with open(record_path(tree_dir), "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1, sort_keys=True)
        f.write("\n")


def load_record(tree_dir: str) -> dict | None:
    try:
        with open(record_path(tree_dir), encoding="utf-8") as f:
            rec = json.load(f)
    except (OSError, json.JSONDecodeError):
        return None
    return rec if rec.get("schema") == RECORD_SCHEMA else None


def path_state(rec: dict | None, path: str, on_disk: bytes | None) -> tuple[str, str]:
    """Classify one annotated path: (state, detail).

    state is one of: verified-present, deleted, renamed, unverified-present,
    unverified-absent, wrong-commit.
    """
    if rec is None:
        return ("unverified-present", "no acquisition record") if on_disk is not None else (
            "unverified-absent", "no acquisition record")
    if rec.get("head_commit") != rec.get("requested_commit"):
        return "wrong-commit", "; ".join(rec.get("errors") or []) or "commit mismatch"
    info = (rec.get("paths") or {}).get(path)
    if not info:
        return ("unverified-present" if on_disk is not None else "unverified-absent",
                "path not covered by the acquisition record")
    if info.get("state") == "present":
        if on_disk is None:
            return "unverified-absent", "recorded present but missing on disk"
        if git_blob_id(on_disk) != info.get("blob"):
            return "unverified-present", "on-disk content differs from the recorded blob"
        return "verified-present", info["blob"]
    if info.get("state") == "absent":
        reason = info.get("reason")
        if reason == "deleted":
            return "deleted", "deleted by the fix commit (git diff)"
        if reason == "renamed":
            return "renamed", f"renamed to {info.get('renamed_to')}"
        return "unverified-absent", "absent at commit; deletion vs rename not established"
    return ("unverified-present" if on_disk is not None else "unverified-absent",
            f"acquisition state {info.get('state')!r}")
