"""Chat-completions adapter for non-Anthropic model families (stdlib HTTP only).

Selected only by ``--provider openai-compatible`` with an explicit ``base_url`` and
``model``. The API key is read from the environment variable named by
``api_key_env`` (default OPENAI_API_KEY) and is optional for local servers. Used to
evaluate a second model family; the JSON contract is requested in the prompt and
validated by the assessor, since response-format support varies by server.
"""
from __future__ import annotations

import json
import os
import socket
import urllib.error
import urllib.request

from . import ModelRequest, ModelResponse, Provider, ProviderError, timed


class OpenAICompatibleProvider(Provider):
    name = "openai-compatible"
    remote = True

    def __init__(self, model: str | None = None, base_url: str | None = None,
                 api_key_env: str = "OPENAI_API_KEY", timeout: float = 600.0,
                 json_mode: bool = True, **_ignored):
        if not model or not base_url:
            raise ProviderError("configuration", "openai-compatible needs --model and "
                                "--base-url")
        self.model, self.base_url = model, base_url.rstrip("/")
        self.api_key = os.environ.get(api_key_env, "")
        self.timeout, self.json_mode = timeout, json_mode
        self.remote = not self.base_url.startswith(("http://localhost", "http://127.0.0.1"))

    def identity(self) -> dict:
        return {"provider": self.name, "model": self.model, "base_url": self.base_url}

    @timed
    def complete(self, req: ModelRequest) -> ModelResponse:
        body = {"model": self.model, "max_tokens": req.max_tokens,
                "messages": [{"role": "system", "content": req.system},
                             {"role": "user", "content": req.user}]}
        if self.json_mode:
            body["response_format"] = {"type": "json_object"}
        headers = {"Content-Type": "application/json"}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        r = urllib.request.Request(f"{self.base_url}/chat/completions",
                                   data=json.dumps(body).encode(), headers=headers)
        try:
            with urllib.request.urlopen(r, timeout=self.timeout) as resp:
                doc = json.loads(resp.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            kind = "provider-unavailable" if e.code in (401, 403) else (
                "configuration" if e.code in (400, 404) else "provider-error")
            raise ProviderError(kind, f"HTTP {e.code}: {e.read()[:300]!r}") from e
        except (socket.timeout, TimeoutError) as e:
            raise ProviderError("timeout", str(e)) from e
        except (urllib.error.URLError, OSError) as e:
            raise ProviderError("provider-unavailable", str(e)) from e
        except json.JSONDecodeError as e:
            raise ProviderError("provider-error", f"non-JSON response: {e}") from e
        try:
            choice = doc["choices"][0]
            text = choice["message"]["content"] or ""
        except (KeyError, IndexError, TypeError) as e:
            raise ProviderError("provider-error", f"unexpected response shape: {e}") from e
        if choice.get("finish_reason") == "length":
            raise ProviderError("malformed-output", "response truncated at max_tokens")
        u = doc.get("usage") or {}
        return ModelResponse(text=text, served_model=doc.get("model", self.model),
                             usage={"input_tokens": int(u.get("prompt_tokens", 0) or 0),
                                    "output_tokens": int(u.get("completion_tokens", 0) or 0)})
