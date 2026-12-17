"""Anthropic Messages API adapter (official SDK; optional extra ``vygl-rules[anthropic]``).

Selected only by ``--provider anthropic``. Credentials are resolved by the SDK
(ANTHROPIC_API_KEY, ANTHROPIC_AUTH_TOKEN, or an ``ant auth login`` profile).

Choices, and why:
* The response is constrained with structured outputs (``output_config.format``
  json_schema). That guarantees syntax only; the assessor still validates meaning.
* No sampling parameters are sent (current models reject temperature/top_p).
  Thinking is left at the model default; ``effort`` is configurable and recorded.
* Refusal fallbacks are OFF by default here: a fallback would let a different
  model produce the verdict than the one named in the analysis identity. Enable
  with ``fallbacks=True``; the model that actually served is always recorded.
* ``stop_reason`` "refusal" and "max_tokens" are operational errors, never verdicts.
"""
from __future__ import annotations

from . import ModelRequest, ModelResponse, Provider, ProviderError, timed


class AnthropicProvider(Provider):
    name = "anthropic"
    remote = True

    def __init__(self, model: str = "claude-opus-5", effort: str | None = "high",
                 fallbacks: bool = False, timeout: float = 600.0, max_retries: int = 2,
                 **_ignored):
        self.model, self.effort, self.fallbacks = model, effort, fallbacks
        try:
            import anthropic  # noqa: F401  (optional dependency)
        except ImportError as e:
            raise ProviderError("configuration", "the anthropic provider needs the "
                                "official SDK: pip install 'vygl-rules[anthropic]'") from e
        self._anthropic = anthropic
        self._client = anthropic.Anthropic(timeout=timeout, max_retries=max_retries)

    def identity(self) -> dict:
        return {"provider": self.name, "model": self.model, "effort": self.effort,
                "fallbacks": "default" if self.fallbacks else None}

    @timed
    def complete(self, req: ModelRequest) -> ModelResponse:
        a = self._anthropic
        params = dict(model=self.model, max_tokens=req.max_tokens, system=req.system,
                      messages=[{"role": "user", "content": req.user}])
        output_config = {}
        if self.effort:
            output_config["effort"] = self.effort
        if req.schema:
            output_config["format"] = {"type": "json_schema", "schema": req.schema}
        if output_config:
            params["output_config"] = output_config
        try:
            if self.fallbacks:
                resp = self._client.beta.messages.create(
                    betas=["server-side-fallback-2026-07-01"], fallbacks="default", **params)
            else:
                resp = self._client.messages.create(**params)
        except a.APITimeoutError as e:
            raise ProviderError("timeout", str(e)) from e
        except (a.AuthenticationError, a.PermissionDeniedError) as e:
            raise ProviderError("provider-unavailable", f"credentials rejected: {e}") from e
        except a.NotFoundError as e:
            raise ProviderError("configuration", f"model or endpoint not found: {e}") from e
        except a.BadRequestError as e:
            raise ProviderError("configuration", f"request rejected: {e}") from e
        except a.RateLimitError as e:
            raise ProviderError("provider-error", f"rate limited: {e}") from e
        except a.APIStatusError as e:
            raise ProviderError("provider-error", f"HTTP {e.status_code}: {e}") from e
        except a.APIConnectionError as e:
            raise ProviderError("provider-unavailable", f"connection failed: {e}") from e
        if resp.stop_reason == "refusal":
            cat = getattr(getattr(resp, "stop_details", None), "category", None)
            raise ProviderError("provider-error", f"model refused (category {cat})")
        if resp.stop_reason == "max_tokens":
            raise ProviderError("malformed-output", "response truncated at max_tokens")
        text = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text")
        u = resp.usage
        usage = {"input_tokens": int(getattr(u, "input_tokens", 0) or 0),
                 "output_tokens": int(getattr(u, "output_tokens", 0) or 0)}
        return ModelResponse(text=text, served_model=getattr(resp, "model", self.model),
                             usage=usage)
