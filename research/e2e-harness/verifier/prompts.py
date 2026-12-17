"""Public names for the vendored (verbatim) Vigil prompt + parse functions.

These are re-exports of the byte-identical slices in `_vendored.py`. Do not
reimplement here — that would break the fidelity guarantee. To change behaviour,
change Vigil and re-run scripts/sync_from_vigil.py.
"""
from __future__ import annotations

from verifier._vendored import (  # noqa: F401  (re-export)
    DEFAULT_SYSTEM_PROMPT,
    MAX_SNIPPET_CHARS,
    _annotate_version_mismatch,
    _build_user_prompt,
    _get_system_prompt,
    _parse_llm_response,
    _render_memories_block,
    _validate_memories_applied,
)

# Stable public aliases (the underscored names are Vigil-internal).
build_user_prompt = _build_user_prompt
get_system_prompt = _get_system_prompt
parse_llm_response = _parse_llm_response
render_memories_block = _render_memories_block
validate_memories_applied = _validate_memories_applied
