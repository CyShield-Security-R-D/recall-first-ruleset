#!/usr/bin/env python3
"""Checkpointing, provider-load-balanced verify runner (throughput adaptation).

Why this exists: OpenRouter's DEFAULT routing pins qwen3-coder-next to a single
upstream provider, which serves requests ~serially (~5.4 s/call) -> a full 6.5k
finding run would take ~10 h. This runner keeps the verification logic
byte-identical to Vigil (same `build_user_prompt` / `get_system_prompt` /
`parse_llm_response` / enum coercion as `verifier/verify.py`) and changes ONLY
the transport: it round-robins each request across the model's 4 OpenRouter
provider endpoints via the `provider.only` routing field. That is a pure
transport change (which backend serves the identical prompt); it does not touch
the prompt or the parse, so the fidelity gate still holds.

Resumability (the user's "preserve progress for the validated findings" ask):
each verdict is appended to a JSONL checkpoint AS SOON AS it lands and flushed.
Re-running skips fingerprints already in the checkpoint, so a crash/kill loses
nothing. Verdicts are keyed by Vigil's dedup fingerprint, so each unique finding
costs exactly one LLM call (mirrors the platform cache).

Usage:
  VYGL_AI_API_KEY=sk-or-... python -m scripts.verify_ckpt \
      --findings out/findings.json --ckpt out/verdicts_run1.jsonl [--concurrency 16]
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import sys
import time

import httpx

from verifier.prompts import build_user_prompt, get_system_prompt, parse_llm_response

MODEL = os.environ.get("VYGL_AI_MODEL", "qwen/qwen3-coder-next")
BASE = os.environ.get("VYGL_AI_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
KEY = os.environ.get("VYGL_AI_API_KEY", "")
# The 4 provider endpoints serving qwen3-coder-next (from /models/.../endpoints).
PROVIDERS = os.environ.get(
    "VYGL_AI_PROVIDERS", "Ionstream,Parasail,StreamLake,Novita"
).split(",")

VALID_V = {"true_positive", "false_positive", "uncertain"}
VALID_C = {"high", "medium", "low"}

# System prompt is exactly Vigil's DEFAULT (no custom instructions/memories) —
# identical to what verifier/verify.py builds for the benchmark org.
SYSP = get_system_prompt({"provider": "openai_compatible", "model": MODEL}, memories=[])


def fingerprint(f: dict) -> str:
    norm = " ".join((f.get("snippet") or "").split())
    key = f"{f.get('scan_type')}|{f.get('rule_id_external')}|{f.get('file_path')}|{f.get('start_line')}|{norm}"
    return hashlib.sha256(key.encode()).hexdigest()


async def verify_one(client, idx, fp, f, sem, lock, fh):
    prov = PROVIDERS[idx % len(PROVIDERS)]
    body = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSP},
            {"role": "user", "content": build_user_prompt(f)},
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0.1,
        "provider": {"only": [prov]},  # transport routing ONLY
    }
    rec = None
    async with sem:
        for attempt in range(5):
            try:
                r = await client.post(
                    f"{BASE}/chat/completions",
                    headers={"Authorization": f"Bearer {KEY}"},
                    json=body,
                    timeout=90.0,
                )
                if r.status_code != 200:
                    raise ValueError(f"{r.status_code}: {r.text[:200]}")
                txt = r.json()["choices"][0]["message"]["content"]
                res = parse_llm_response(txt)  # vendored-verbatim parse
                v, c = res.get("verdict"), res.get("confidence")
                if v not in VALID_V:
                    v = "uncertain"
                if c not in VALID_C:
                    c = "medium"
                rec = {"fp": fp, "file": os.path.basename(f.get("file_path") or ""),
                       "cwes": f.get("cwes") or [], "verdict": v, "confidence": c,
                       "provider": prov}
                break
            except Exception as exc:  # noqa: BLE001
                if attempt == 4:
                    rec = {"fp": fp, "file": os.path.basename(f.get("file_path") or ""),
                           "cwes": f.get("cwes") or [], "verdict": None, "confidence": None,
                           "error": f"{type(exc).__name__}: {exc}"[:200], "provider": prov}
                else:
                    await asyncio.sleep(2 ** attempt)
    async with lock:
        fh.write(json.dumps(rec) + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    return rec


async def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--findings", required=True)
    ap.add_argument("--ckpt", required=True)
    ap.add_argument("--concurrency", type=int, default=16)
    args = ap.parse_args()

    if not KEY:
        print("error: VYGL_AI_API_KEY not set", file=sys.stderr)
        return 2

    findings = json.load(open(args.findings))
    uniq: dict[str, dict] = {}
    for f in findings:
        uniq.setdefault(fingerprint(f), f)

    done: set[str] = set()
    if os.path.exists(args.ckpt):
        for line in open(args.ckpt):
            line = line.strip()
            if line:
                try:
                    r = json.loads(line)
                    # a prior error row is retried, not treated as done
                    if r.get("verdict") is not None:
                        done.add(r["fp"])
                except json.JSONDecodeError:
                    pass
    todo = [(fp, f) for fp, f in uniq.items() if fp not in done]
    print(f"findings={len(findings)} unique={len(uniq)} already_done={len(done)} "
          f"todo={len(todo)} providers={PROVIDERS} conc={args.concurrency}", flush=True)
    if not todo:
        print("nothing to do — checkpoint complete", flush=True)
        return 0

    sem = asyncio.Semaphore(args.concurrency)
    lock = asyncio.Lock()
    t0 = time.monotonic()
    n = {"done": 0}
    with open(args.ckpt, "a") as fh:
        async with httpx.AsyncClient() as client:
            async def wrap(i, fp, f):
                await verify_one(client, i, fp, f, sem, lock, fh)
                n["done"] += 1
                if n["done"] % 50 == 0:
                    el = time.monotonic() - t0
                    rate = n["done"] / el
                    eta = (len(todo) - n["done"]) / rate / 60 if rate else 0
                    print(f"  {n['done']}/{len(todo)}  {rate:.2f} calls/s  eta {eta:.0f} min",
                          flush=True)
            await asyncio.gather(*[wrap(i, fp, f) for i, (fp, f) in enumerate(todo)])
    el = time.monotonic() - t0
    print(f"DONE {n['done']} calls in {el/60:.1f} min ({n['done']/el:.2f}/s)", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
