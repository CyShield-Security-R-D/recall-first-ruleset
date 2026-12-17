"""GOLDEN FIDELITY TEST — the acceptance gate for "100% similarity".

Imports the LIVE Vigil functions from ~/vigil and asserts that the vendored
copies produce byte-identical output for every fixture finding. If Vigil's
prompt/parse ever drifts and scripts/sync_from_vigil.py hasn't been re-run,
these assertions fail — that is the drift guard.

If ~/vigil is not importable (deps missing / not checked out), the fidelity
tests SKIP with a loud warning: fidelity is unverified this run, but the
harness still functions. Set VIGIL_PATH to point at a checkout.
"""
from __future__ import annotations

import os
import sys

import pytest

from tests.fixtures.findings import FINDINGS
from verifier import prompts as ours

VIGIL_PATH = os.environ.get("VIGIL_PATH", os.path.expanduser("~/vigil"))


def _load_live():
    """Import Vigil's live llm_service, or return None if unavailable."""
    for sub in ("api/src", "shared/src"):
        p = os.path.join(VIGIL_PATH, sub)
        if p not in sys.path:
            sys.path.insert(0, p)
    try:
        import vigil_api.services.llm_service as live  # type: ignore
        return live
    except Exception as exc:  # noqa: BLE001
        print(f"\n[fidelity] LIVE Vigil not importable ({type(exc).__name__}: {exc}); "
              f"SKIPPING drift checks. Set VIGIL_PATH to a checkout to verify.", file=sys.stderr)
        return None


live = _load_live()
requires_live = pytest.mark.skipif(live is None, reason="live Vigil not importable")

# Emit an unmissable warning at collection time when fidelity is unverified.
if live is None:
    import warnings
    warnings.warn(
        "FIDELITY UNVERIFIED: ~/vigil not importable, so byte-identity to the "
        "platform is not checked this run. Numbers produced now are pipeline-"
        "faithful only if the vendored code is in sync.",
        stacklevel=1,
    )


@requires_live
def test_system_prompt_identical_default():
    assert ours.DEFAULT_SYSTEM_PROMPT == live.DEFAULT_SYSTEM_PROMPT
    assert ours.MAX_SNIPPET_CHARS == live.MAX_SNIPPET_CHARS


@requires_live
def test_get_system_prompt_identical_no_memories():
    cfg = {}
    assert ours.get_system_prompt(cfg, memories=[]) == live._get_system_prompt(cfg, memories=[])


@requires_live
def test_get_system_prompt_identical_with_memories():
    cfg = {"custom_instructions": "Prefer false_positive for /vendor/ paths."}
    mems = [
        {"id": "u1", "scope": "rule", "rule": "sql-injection", "why": "ORM-wrapped", "how_to_apply": "mark FP"},
        {"id": "u2", "scope": "global", "text": "legacy text memory"},
    ]
    assert ours.get_system_prompt(cfg, memories=mems) == live._get_system_prompt(cfg, memories=mems)


@requires_live
@pytest.mark.parametrize("finding", FINDINGS, ids=lambda f: f["rule_id_external"])
def test_build_user_prompt_identical(finding):
    # SCA/container inject today's date; both calls run within the same test so
    # the date matches. Compare byte-for-byte.
    assert ours.build_user_prompt(finding) == live._build_user_prompt(finding)


@requires_live
@pytest.mark.parametrize("text", [
    '{"verdict": "true_positive", "confidence": "high", "reasoning": "ok", "suggested_fix": null}',
    'Here is my analysis:\n{"verdict":"false_positive","confidence":"medium","reasoning":"parameterized"}',
    '{"verdict": "uncertain", "confidence": "low", "reasoning": "code = "x"", "suggested_fix": null,}',  # needs repair
])
def test_parse_llm_response_identical(text):
    try:
        ours_out = ours.parse_llm_response(text)
        ours_err = None
    except Exception as e:  # noqa: BLE001
        ours_out, ours_err = None, type(e).__name__
    try:
        live_out = live._parse_llm_response(text)
        live_err = None
    except Exception as e:  # noqa: BLE001
        live_out, live_err = None, type(e).__name__
    assert ours_out == live_out
    assert ours_err == live_err


# --- Non-live smoke tests (always run): the harness must at least function. ---

def test_vendored_prompt_smoke():
    p = ours.build_user_prompt(FINDINGS[0])
    assert "## Security Finding Analysis Request" in p
    assert "**Taint Dataflow:**" in p
    assert "CWE-89" in p


def test_enum_shape_present():
    assert '"verdict"' in ours.DEFAULT_SYSTEM_PROMPT
    assert "true_positive" in ours.DEFAULT_SYSTEM_PROMPT
