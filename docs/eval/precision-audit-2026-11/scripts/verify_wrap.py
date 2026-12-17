#!/usr/bin/env python3
"""Run the e2e-harness verifier with one extra field in the request body.

    VYGL_AI_EXTRA_BODY='{"reasoning_effort":"none"}' verify_wrap.py verify --in F --out V ...

Same accommodation as the harness's own VYGL_AI_DISABLE_THINKING for Z.ai (see
verifier/providers.py), for servers that need a different switch: the prompt, the system
prompt, temperature, response_format and the response parsing are the harness's; only the
transport body gains the given fields. The harness itself is not modified.
Any run using it must say so: the request is not byte-identical to the platform's."""
import json, os, sys
H = '/home/user/vygl_evaluation/work/vygl-research/e2e-harness'
sys.path.insert(0, H)
os.chdir(H)
import httpx  # noqa: E402
from verifier import providers, verify as vmod  # noqa: E402
from verifier._vendored import DEFAULT_SYSTEM_PROMPT  # noqa: E402

EXTRA = json.loads(os.environ['VYGL_AI_EXTRA_BODY'])
USAGE_LOG = os.environ.get('VYGL_USAGE_LOG')  # optional JSONL sidecar, one line per call


async def call_openai_extra(prompt, api_key, model, base_url="https://api.openai.com/v1", system_prompt="",
                            max_tokens=None, timeout=60.0):
    payload = {"model": model,
               "messages": [{"role": "system", "content": system_prompt or DEFAULT_SYSTEM_PROMPT},
                            {"role": "user", "content": prompt}],
               "response_format": {"type": "json_object"}, "temperature": 0.1, **EXTRA}
    if max_tokens:
        payload["max_tokens"] = max_tokens
    async with httpx.AsyncClient(timeout=timeout, follow_redirects=False) as client:
        resp = await client.post(f"{base_url.rstrip('/')}/chat/completions",
                                 headers={"Authorization": f"Bearer {api_key}"}, json=payload)
        if resp.status_code != 200:
            raise ValueError(f"LLM API error: {resp.status_code} - {resp.text[:200]}")
        body = resp.json()
        usage = body.get("usage")
        if USAGE_LOG:  # accounting only: which upstream served the call and what it cost
            with open(USAGE_LOG, "a") as fh:
                fh.write(json.dumps({"id": body.get("id"), "provider": body.get("provider"),
                                     "model": body.get("model"), "usage": usage}) + "\n")
        return body["choices"][0]["message"]["content"], usage if isinstance(usage, dict) else None

providers.call_openai = call_openai_extra
if hasattr(vmod, 'call_openai'):
    vmod.call_openai = call_openai_extra
from pipeline import run as prun  # noqa: E402
sys.argv = ['pipeline.run'] + sys.argv[1:]
sys.exit(prun.main() if hasattr(prun, 'main') else 0)
