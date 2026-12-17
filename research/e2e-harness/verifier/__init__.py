"""vygl-research verifier — a byte-for-byte replica of Vigil's AI finding verifier.

The prompt/parse functions live in `_vendored.py` (auto-generated verbatim from
Vigil by scripts/sync_from_vigil.py). This package exposes them under stable
public names and adds the config + orchestration needed to run them offline,
with zero runtime dependency on the Vigil platform.
"""
