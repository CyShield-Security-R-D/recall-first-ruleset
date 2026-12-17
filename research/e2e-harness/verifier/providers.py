"""Public names for the vendored (verbatim) Vigil provider calls.

Byte-identical to Vigil: OpenAI/OpenAI-compatible (`response_format=json_object`,
temperature 0.1), Anthropic, and Bedrock — all non-streaming, as the verify path
uses. Re-exported from `_vendored.py`; do not edit here.
"""
from __future__ import annotations

from verifier._vendored import (  # noqa: F401  (re-export)
    _call_anthropic,
    _call_bedrock,
    _call_openai,
)

call_anthropic = _call_anthropic
call_bedrock = _call_bedrock


# ---------------------------------------------------------------- provider quirk
# Z.ai's GLM models default to an interleaved "thinking" mode. glm-5.3-flash spends
# its ENTIRE completion budget on reasoning tokens and returns `content` empty:
# measured 512/512 and 2048/2048 completion tokens for 0 characters of reply, so
# every call either parses as nothing or trips the vendored 60s timeout. Z.ai's
# documented switch is a top-level `thinking: {"type": "disabled"}` field, which the
# vendored payload has no reason to carry (no other provider accepts it).
#
# Setting VYGL_AI_DISABLE_THINKING=1 replays the vendored request with that one
# field added. Prompt construction and response parsing are untouched and still come
# from _vendored.py -- only the transport body differs, and only for this provider.
# Any run using it MUST say so: the request body is no longer byte-identical to the
# platform's. glm-5.3 (non-flash) needs none of this and runs unmodified.
import json as _json  # noqa: E402
import os as _os  # noqa: E402

import httpx as _httpx  # noqa: E402

from verifier._vendored import LLM_PROVIDER_HOSTS, is_safe_outbound_url  # noqa: E402


async def _call_openai_no_thinking(prompt: str, api_key: str, model: str,
                                   base_url: str = "https://api.openai.com/v1",
                                   system_prompt: str = "",
                                   max_tokens: int | None = None,
                                   timeout: float = 60.0) -> tuple[str, dict | None]:
    is_safe_outbound_url(base_url, allowed_hosts=LLM_PROVIDER_HOSTS)
    messages = ([{"role": "system", "content": system_prompt}] if system_prompt else []) + [
        {"role": "user", "content": prompt}]
    payload = {"model": model, "messages": messages, "temperature": 0.1,
               "response_format": {"type": "json_object"},
               "thinking": {"type": "disabled"}}
    if max_tokens:
        payload["max_tokens"] = max_tokens
    async with _httpx.AsyncClient(timeout=timeout, follow_redirects=False) as client:
        resp = await client.post(f"{base_url.rstrip('/')}/chat/completions",
                                 headers={"Authorization": f"Bearer {api_key}",
                                          "Content-Type": "application/json"},
                                 json=payload)
        if resp.status_code != 200:
            raise ValueError(f"LLM API error: {resp.status_code} - {resp.text[:200]}")
        data = resp.json()
        return data["choices"][0]["message"]["content"], data.get("usage")


call_openai = (_call_openai_no_thinking
               if _os.environ.get("VYGL_AI_DISABLE_THINKING") == "1"
               else _call_openai)
