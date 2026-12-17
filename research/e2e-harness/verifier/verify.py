"""Orchestration — a faithful copy of Vigil's `verify_finding` (llm_service.py
858-931) with the DB usage-logging (`_record_llm_usage`) removed. The prompt
build, provider dispatch, response parse, and verdict/confidence enum-coercion
are identical to the platform; the telemetry does not affect the verdict.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone

from verifier.prompts import (
    build_user_prompt,
    get_system_prompt,
    parse_llm_response,
    validate_memories_applied,
)
from verifier.providers import call_anthropic, call_bedrock, call_openai


def _mock_raw(finding: dict) -> str:
    """Deterministic stand-in for a real model (provider='mock'). NOT a verifier —
    it exists only to exercise the scan->verify->emit->score plumbing offline/in
    CI without credentials. Verdict is a stable hash of the finding, so runs are
    repeatable. The output still flows through the REAL parse + enum coercion."""
    h = int(hashlib.sha256(
        f"{finding.get('rule_id_external')}|{finding.get('file_path')}|{finding.get('start_line')}".encode()
    ).hexdigest(), 16)
    verdict = ["true_positive", "false_positive", "uncertain"][h % 3]
    return json.dumps({
        "verdict": verdict, "confidence": "medium",
        "reasoning": "[MOCK] deterministic plumbing stub — not a real verdict.",
        "suggested_fix": None, "memories_applied": [],
    })


async def verify_finding(
    finding_data: dict,
    ai_config: dict,
    memories: list[dict] | None = None,
) -> dict:
    """Return {verdict, confidence, reasoning, suggested_fix, memories_applied,
    model, verified_at} — the exact shape Vigil stores in
    finding.metadata['ai_verification']."""
    provider = ai_config.get("provider")
    api_key = ai_config.get("api_key")
    model = ai_config.get("model")

    if not provider or not model:
        raise ValueError("AI verification is not configured. Set VYGL_AI_PROVIDER and VYGL_AI_MODEL.")
    if provider not in ("bedrock", "mock") and not api_key:
        raise ValueError("API key is required (VYGL_AI_API_KEY).")

    prompt = build_user_prompt(finding_data)
    system_prompt = get_system_prompt(ai_config, memories=memories)

    base_url = ai_config.get("base_url", "")

    if provider == "mock":
        raw, _usage = _mock_raw(finding_data), None
    elif provider == "openai":
        raw, _usage = await call_openai(prompt, api_key, model, base_url or "https://api.openai.com/v1", system_prompt)
    elif provider == "openai_compatible":
        if not base_url:
            raise ValueError("Base URL is required for OpenAI-compatible providers (VYGL_AI_BASE_URL).")
        raw, _usage = await call_openai(prompt, api_key, model, base_url, system_prompt)
    elif provider == "anthropic":
        raw, _usage = await call_anthropic(prompt, api_key, model, system_prompt)
    elif provider == "bedrock":
        region = ai_config.get("region", "us-east-1")
        raw, _usage = await call_bedrock(prompt, model, system_prompt, region=region, access_key=ai_config.get("access_key", ""), secret_key=api_key)
    else:
        raise ValueError(f"Unsupported LLM provider: {provider}")

    result = parse_llm_response(raw)

    valid_verdicts = {"true_positive", "false_positive", "uncertain"}
    valid_confidence = {"high", "medium", "low"}
    if result.get("verdict") not in valid_verdicts:
        result["verdict"] = "uncertain"
    if result.get("confidence") not in valid_confidence:
        result["confidence"] = "medium"

    return {
        "verdict": result["verdict"],
        "confidence": result["confidence"],
        "reasoning": result.get("reasoning", ""),
        "suggested_fix": result.get("suggested_fix"),
        "memories_applied": validate_memories_applied(result.get("memories_applied"), memories),
        "model": model,
        "verified_at": datetime.now(timezone.utc).isoformat(),
    }
