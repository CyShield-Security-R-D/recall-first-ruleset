"""Content identity helpers.

Every persistent identity in this package is derived from bytes, never from
timestamps: a cache key that includes an mtime replays stale results after a
``git checkout`` restores an old mtime, and misses after a no-op ``touch``.
"""
from __future__ import annotations

import hashlib
import json
import os
from typing import Any, Iterable


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def git_blob_id(data: bytes) -> str:
    """The object id git assigns to ``data`` (``git hash-object``), SHA-1 repos.

    Lets a scorer confirm that a file on disk is byte-identical to the blob
    recorded when it was fetched, without shelling out to git.
    """
    h = hashlib.sha1()
    h.update(b"blob %d\0" % len(data))
    h.update(data)
    return h.hexdigest()


def canonical_json(obj: Any) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(obj: Any) -> str:
    """sha256 over the canonical JSON form of ``obj``."""
    return sha256_bytes(canonical_json(obj).encode("utf-8"))


def tree_digest(entries: Iterable[tuple[str, str]]) -> str:
    """Digest of (posix relpath, content sha256) pairs, order-independent.

    Same construction as ingest/gen_version.py's content hash (path NUL digest
    LF), but over hex digests so callers can mix files and synthetic entries.
    """
    h = hashlib.sha256()
    for rel, sha in sorted(entries):
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        h.update(sha.encode("ascii"))
        h.update(b"\n")
    return h.hexdigest()


def files_digest(root: str, suffixes: tuple[str, ...] = (".yaml", ".yml")) -> tuple[str, int]:
    """(digest, count) over every file under ``root`` with one of ``suffixes``.

    ``root`` may also be a single file.
    """
    if os.path.isfile(root):
        return tree_digest([(os.path.basename(root), sha256_file(root))]), 1
    entries = []
    for dirpath, dirs, names in os.walk(root):
        dirs.sort()
        for n in names:
            if n.endswith(suffixes):
                full = os.path.join(dirpath, n)
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                entries.append((rel, sha256_file(full)))
    return tree_digest(entries), len(entries)
