"""Locate the ruleset root (the directory holding rules/, knowledge/, packs/).

Resolution order: explicit argument, $VYGL_RULES_ROOT, the nearest ancestor of the
current directory that has rules/ and knowledge/, then the checkout this package
was imported from. No home-directory layout is assumed.
"""
from __future__ import annotations

import os


class RootNotFound(RuntimeError):
    pass


def _is_root(d: str) -> bool:
    return os.path.isdir(os.path.join(d, "rules")) and os.path.isdir(
        os.path.join(d, "knowledge"))


def find_root(explicit: str | None = None) -> str:
    if explicit:
        d = os.path.abspath(explicit)
        if not _is_root(d):
            raise RootNotFound(f"{d} has no rules/ and knowledge/ directories")
        return d
    env = os.environ.get("VYGL_RULES_ROOT")
    if env:
        return find_root(env)
    d = os.getcwd()
    while True:
        if _is_root(d):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    pkg_parent = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if _is_root(pkg_parent):
        return pkg_parent
    raise RootNotFound("could not find a vygl-rules checkout; pass --root or set "
                       "VYGL_RULES_ROOT")
