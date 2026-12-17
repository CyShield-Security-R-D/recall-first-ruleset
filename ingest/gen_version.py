#!/usr/bin/env python3
"""Generate manifest.json — the content-addressed bundle version.

Run via `make version`. With --check (used in CI), regenerates in memory and
fails if the committed manifest.json is stale, instead of writing.

The published version is ``<semver>+<content_hash>``:

  * ``semver``         — human intent, hand-curated in the VERSION file
                         (minor = rules added/removed, patch = rule edits,
                          major = breaking rule-schema/taxonomy change).
  * ``content_hash``   — a deterministic digest over every rule YAML. It changes
                         iff rule content changes, so the version can never
                         silently stay put across a real ruleset change even if
                         someone forgets to bump VERSION.

The hashing algorithm is mirrored byte-for-byte by the downstream consumer
(vigil repo: scripts/vygl_content_hash.py + scripts/sync-vygl-rules.sh), which
recomputes it from the vendored YAMLs and cross-checks it against this manifest.
Keep the two in sync if you ever change the algorithm.
"""

from __future__ import annotations

import hashlib
import json
import os
import sys

RULES = "rules"
VERSION = "VERSION"
MANIFEST = "manifest.json"


def _rule_files(root: str) -> list[tuple[str, str]]:
    """All rule YAMLs under ``root`` as (posix_relpath, fullpath), sorted by relpath."""
    out: list[tuple[str, str]] = []
    for dirpath, _dirs, names in os.walk(root):
        for n in names:
            if n.endswith((".yaml", ".yml")):
                full = os.path.join(dirpath, n)
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                out.append((rel, full))
    out.sort(key=lambda x: x[0])
    return out


def content_hash(root: str = RULES) -> tuple[str, int]:
    """Return (12-hex content hash, rule_count) over the rule YAMLs under ``root``.

    Hash = sha256 of, for each rule file in sorted relpath order:
        <relpath> NUL <sha256(file bytes)> LF
    Path-sensitive (a rename changes the hash) and order-independent of the
    filesystem walk. Truncated to 12 hex — ample to avoid collisions for a
    versioning key, short enough to read.
    """
    h = hashlib.sha256()
    files = _rule_files(root)
    for rel, full in files:
        h.update(rel.encode("utf-8"))
        h.update(b"\0")
        with open(full, "rb") as f:
            h.update(hashlib.sha256(f.read()).digest())
        h.update(b"\n")
    return h.hexdigest()[:12], len(files)


def _semver() -> str:
    try:
        with open(VERSION, encoding="utf-8") as f:
            return f.read().strip() or "0.0.0"
    except FileNotFoundError:
        return "0.0.0"


def render() -> str:
    semver = _semver()
    digest, rule_count = content_hash()
    manifest = {
        "version": f"{semver}+{digest}",
        "semver": semver,
        "content_hash": digest,
        "rule_count": rule_count,
    }
    # Deterministic, stable-key JSON so --check is a pure content comparison
    # (no timestamps, no key reordering).
    return json.dumps(manifest, indent=2, sort_keys=False) + "\n"


def main() -> int:
    check = "--check" in sys.argv
    rendered = render()

    if check:
        try:
            with open(MANIFEST, encoding="utf-8") as f:
                current = f.read()
        except FileNotFoundError:
            current = None
        if current != rendered:
            print(
                "error: manifest.json is stale — run `make version` and commit.",
                file=sys.stderr,
            )
            return 1
        return 0

    with open(MANIFEST, "w", encoding="utf-8") as f:
        f.write(rendered)
    data = json.loads(rendered)
    print(f"wrote {MANIFEST}: version {data['version']} ({data['rule_count']} rules)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
