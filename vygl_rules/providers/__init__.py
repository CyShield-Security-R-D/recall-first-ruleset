"""Model providers for assessment. None is the default.

Offline providers (no network): ``replay`` (recorded responses, keyed by a digest of
the exact request) and ``scripted`` (a callable, for protocol tests). Real inference
is an explicit configuration step: ``anthropic`` (official SDK, optional extra
``vygl-rules[anthropic]``) or ``openai-compatible`` (any endpoint speaking the
chat-completions protocol, e.g. a local model server). Nothing selects a remote
provider implicitly -- an API key in the environment is never enough on its own.

Every failure is a ``ProviderError`` with a kind from the assessment contract; the
assessor turns it into an assessment with status=error and no verdict.
"""
from __future__ import annotations

import json
import os
import time
from dataclasses import dataclass, field
from typing import Callable

from ..hashing import digest

# List prices (USD per million tokens) used only to *estimate* cost in reports.
# Source: Anthropic model table as cached 2026-06-24; unknown models report null.
PRICES = {
    "claude-opus-5": (5.0, 25.0), "claude-opus-5-5": (4.0, 20.0),
    "claude-sonnet-5": (2.0, 10.0), "claude-haiku-4-5": (1.0, 5.0),
    "claude-fable-5-1": (10.0, 50.0), "claude-opus-4-8": (5.0, 25.0),
}


class ProviderError(RuntimeError):
    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind


@dataclass
class ModelRequest:
    system: str
    user: str
    schema: dict | None = None
    max_tokens: int = 16000
    # Not sent to any model and not part of the digest: lets offline providers key
    # authored fixtures by finding (rule, path, line).
    meta: dict = field(default_factory=dict)

    def digest(self) -> str:
        return digest({"system": self.system, "user": self.user, "schema": self.schema,
                       "max_tokens": self.max_tokens})


@dataclass
class ModelResponse:
    text: str
    served_model: str | None = None
    usage: dict = field(default_factory=dict)


class Provider:
    name = "provider"
    remote = False

    def identity(self) -> dict:
        raise NotImplementedError

    def complete(self, req: ModelRequest) -> ModelResponse:
        raise NotImplementedError


class ScriptedProvider(Provider):
    """Deterministic provider for protocol tests: fn(request) -> text or raise."""
    name = "scripted"

    def __init__(self, fn: Callable[[ModelRequest], str], model: str = "scripted-1"):
        self.fn, self.model = fn, model

    def identity(self) -> dict:
        return {"provider": self.name, "model": self.model}

    def complete(self, req: ModelRequest) -> ModelResponse:
        return ModelResponse(text=self.fn(req), served_model=self.model,
                             usage={"input_tokens": 0, "output_tokens": 0})


class ReplayProvider(Provider):
    """Serve responses recorded by RecordingProvider; a missing key is an error.

    Identical requests (evaluation repeats) are served in the order they were
    recorded; asking for more occurrences than were recorded is an error, never a
    silent reuse of an earlier response.
    """
    name = "replay"

    def __init__(self, path: str):
        self.path = path
        self.records: dict[str, list[dict]] = {}
        self.served: dict[str, int] = {}
        self.header: dict = {}
        if not os.path.isfile(path):
            raise ProviderError("configuration", f"no recording at {path}")
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                if rec.get("type") == "header":
                    self.header = rec
                else:
                    self.records.setdefault(rec["request"], []).append(rec)

    def identity(self) -> dict:
        return {"provider": "replay", "model": self.header.get("model"),
                "recorded_from": self.header.get("provider"),
                "recording": os.path.basename(self.path)}

    def complete(self, req: ModelRequest) -> ModelResponse:
        key = req.digest()
        recs, n = self.records.get(key) or [], self.served.get(key, 0)
        if n >= len(recs):
            raise ProviderError("no-recorded-response",
                                f"no recorded response for request {key[:12]}"
                                + (f" (occurrence {n + 1}; {len(recs)} recorded)" if recs else ""))
        self.served[key] = n + 1
        rec = recs[n]
        if rec.get("error"):
            raise ProviderError(rec["error"]["kind"], rec["error"]["message"])
        return ModelResponse(text=rec["text"], served_model=rec.get("served_model"),
                             usage=rec.get("usage") or {})


class AuthoredProvider(Provider):
    """Hand-written responses for demos and protocol tests, keyed "<rule>@<path>:<line>".

    These are NOT model outputs. The identity says so, so nothing produced with them
    can be mistaken for a measurement of a model.
    """
    name = "authored"

    def __init__(self, path: str | list[str]):
        import yaml
        from ..hashing import digest, sha256_file
        paths = [path] if isinstance(path, str) else list(path)
        self.responses, shas = {}, []
        for p in paths:
            if not os.path.isfile(p):
                raise ProviderError("configuration", f"no authored responses at {p}")
            try:
                with open(p, encoding="utf-8") as f:
                    doc = yaml.safe_load(f) or {}
            except yaml.YAMLError as e:
                raise ProviderError("configuration",
                                    f"unreadable authored responses {p}: {e}") from e
            for k, v in (doc.get("responses") or {}).items():
                if k in self.responses:
                    raise ProviderError("configuration", f"authored response {k} defined twice")
                self.responses[k] = v
            shas.append(sha256_file(p))
        self.path = paths[0] if len(paths) == 1 else f"{len(paths)} files"
        self.sha = shas[0] if len(shas) == 1 else digest(shas)

    def identity(self) -> dict:
        return {"provider": "authored", "model": "none: hand-written fixture responses",
                "fixture": os.path.basename(self.path), "fixture_sha256": self.sha}

    def complete(self, req: ModelRequest) -> ModelResponse:
        m = req.meta
        key = f"{m.get('rule')}@{m.get('path')}:{m.get('line')}"
        r = self.responses.get(key)
        if r is None:
            raise ProviderError("no-recorded-response", f"no authored response for {key}")
        if isinstance(r, dict) and r.get("error"):
            raise ProviderError(r["error"]["kind"], r["error"]["message"])
        text = r if isinstance(r, str) else json.dumps(r)
        return ModelResponse(text=text, served_model=None, usage={})


class RecordingProvider(Provider):
    """Wrap a real provider and append every exchange (errors included) to a JSONL file."""

    def __init__(self, inner: Provider, path: str):
        self.inner, self.path = inner, path
        self.name = inner.name
        self.remote = inner.remote
        if not os.path.isfile(path):
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(json.dumps({"type": "header", **inner.identity()}) + "\n")

    def identity(self) -> dict:
        return self.inner.identity()

    def complete(self, req: ModelRequest) -> ModelResponse:
        rec = {"type": "response", "request": req.digest()}
        try:
            resp = self.inner.complete(req)
            rec.update({"text": resp.text, "served_model": resp.served_model,
                        "usage": resp.usage})
            return resp
        except ProviderError as e:
            rec["error"] = {"kind": e.kind, "message": str(e)[:500]}
            raise
        finally:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps(rec) + "\n")


class BudgetedProvider(Provider):
    """Enforce a call budget; exceeding it is an operational error, not a verdict."""

    def __init__(self, inner: Provider, max_calls: int):
        self.inner, self.max_calls, self.calls = inner, max_calls, 0
        self.name, self.remote = inner.name, inner.remote

    def identity(self) -> dict:
        return self.inner.identity()

    def complete(self, req: ModelRequest) -> ModelResponse:
        if self.calls >= self.max_calls:
            raise ProviderError("budget-exhausted", f"call budget of {self.max_calls} spent")
        self.calls += 1
        return self.inner.complete(req)


def estimate_cost(model: str | None, usage: dict) -> float | None:
    p = PRICES.get(model or "")
    if not p or "input_tokens" not in usage:
        return None
    return round(usage.get("input_tokens", 0) * p[0] / 1e6 +
                 usage.get("output_tokens", 0) * p[1] / 1e6, 6)


def timed(fn):
    def wrapper(*a, **kw):
        t0 = time.monotonic()
        out = fn(*a, **kw)
        out.usage["latency_ms"] = int((time.monotonic() - t0) * 1000)
        return out
    return wrapper


def make_provider(spec: str | None, model: str | None = None, **opts) -> Provider | None:
    """Build a provider from a CLI/config string. ``None``/"none" means no model."""
    if not spec or spec == "none":
        return None
    if spec == "replay" or spec.startswith("replay:"):
        path = opts.get("responses") or (spec.split(":", 1)[1] if ":" in spec else None)
        if not path:
            raise ProviderError("configuration", "replay needs a responses file")
        return ReplayProvider(path)
    if spec == "authored" or spec.startswith("authored:"):
        path = opts.get("responses") or (spec.split(":", 1)[1] if ":" in spec else None)
        if not path:
            raise ProviderError("configuration", "authored needs a responses file")
        return AuthoredProvider(path)
    if spec == "anthropic":
        from .anthropic_provider import AnthropicProvider
        return AnthropicProvider(model=model or "claude-opus-5", **opts)
    if spec == "openai-compatible":
        from .openai_compatible import OpenAICompatibleProvider
        return OpenAICompatibleProvider(model=model, **opts)
    raise ProviderError("configuration", f"unknown provider {spec!r}")
