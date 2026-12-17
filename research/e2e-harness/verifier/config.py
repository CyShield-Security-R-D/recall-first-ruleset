"""AI provider config — mirrors Vigil's per-org `organizations.settings['ai']`.

Vigil reads provider/model/api_key/base_url/region from a JSONB org-settings
blob. Here we read the same keys from the environment (or a passed dict), so the
same `ai_config` shape flows into the vendored `verify_finding` unchanged.

Reference config that produced BENCHMARKS.md §5 (OpenRouter qwen3-coder-next):
    VYGL_AI_PROVIDER=openai_compatible
    VYGL_AI_BASE_URL=https://openrouter.ai/api/v1
    VYGL_AI_MODEL=qwen/qwen3-coder-next
    VYGL_AI_API_KEY=sk-or-...
"""
from __future__ import annotations

import os


def ai_config_from_env(env: dict | None = None) -> dict:
    """Return the `ai_config` dict Vigil's verify_finding expects."""
    e = env if env is not None else os.environ
    cfg = {
        "provider": e.get("VYGL_AI_PROVIDER", ""),
        "model": e.get("VYGL_AI_MODEL", ""),
        "api_key": e.get("VYGL_AI_API_KEY", ""),
        "base_url": e.get("VYGL_AI_BASE_URL", ""),
        "region": e.get("VYGL_AI_REGION", "us-east-1"),
        "access_key": e.get("VYGL_AI_ACCESS_KEY", ""),
        # No custom prompt / instructions / memories for the benchmark org, so
        # the system prompt is exactly DEFAULT_SYSTEM_PROMPT.
        "system_prompt": e.get("VYGL_AI_SYSTEM_PROMPT", ""),
        "custom_instructions": e.get("VYGL_AI_CUSTOM_INSTRUCTIONS", ""),
    }
    return cfg


def is_configured(cfg: dict) -> bool:
    """Vigil's readiness gate: provider + model (+ api_key unless bedrock)."""
    if not cfg.get("provider") or not cfg.get("model"):
        return False
    # 'mock' is a credential-free plumbing stub (offline/CI); 'bedrock' uses IAM.
    if cfg["provider"] not in ("bedrock", "mock") and not cfg.get("api_key"):
        return False
    return True
