"""End-to-end: scan a corpus with vygl-rules -> verify every finding with the
byte-faithful Vigil verifier -> emit the findings+verdicts JSON that
vygl-rules/benchmark/score_e2e.py consumes.

Usage:
  python -m pipeline.run scan   --engine opengrep --rules <dir> --src <dir> --out findings.json
  python -m pipeline.run verify --in findings.json --out verdicts.json [--concurrency 4 --rpm 60]
  python -m pipeline.run all    --engine opengrep --rules <dir> --src <dir> --out verdicts.json

Verdicts are cached by fingerprint (as the platform dedups) so identical
findings cost one LLM call. `verify` needs VYGL_AI_* env (see verifier/config.py);
without it, run `scan` to produce RAW findings and inspect the pipeline offline.
"""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
import os
import sys
import time

from scan.opengrep_scan import scan_to_findings
from verifier.config import ai_config_from_env, is_configured
from verifier.verify import verify_finding


def _fingerprint(f: dict) -> str:
    """Vigil dedup key: scan_type+rule_id+file_path+start_line+normalized_snippet."""
    norm = " ".join((f.get("snippet") or "").split())
    key = f"{f.get('scan_type')}|{f.get('rule_id_external')}|{f.get('file_path')}|{f.get('start_line')}|{norm}"
    return hashlib.sha256(key.encode()).hexdigest()


def cmd_scan(args) -> int:
    engine = args.engine
    findings = scan_to_findings(engine, args.rules, args.src)
    with open(args.out, "w") as f:
        json.dump(findings, f, indent=2)
    print(f"scan: {len(findings)} findings -> {args.out}")
    return 0


class _RateLimiter:
    """Simple RPM limiter mirroring the platform's AI_VERIFY_RPM gate."""
    def __init__(self, rpm: int):
        self.min_interval = 60.0 / rpm if rpm > 0 else 0.0
        self._lock = asyncio.Lock()
        self._next = 0.0

    async def wait(self):
        if self.min_interval <= 0:
            return
        async with self._lock:
            now = time.monotonic()
            wait = max(0.0, self._next - now)
            self._next = max(now, self._next) + self.min_interval
        if wait:
            await asyncio.sleep(wait)


async def _verify_all(findings: list[dict], cfg: dict, concurrency: int, rpm: int) -> list[dict]:
    sem = asyncio.Semaphore(concurrency)
    limiter = _RateLimiter(rpm)
    cache: dict[str, dict] = {}
    cache_lock = asyncio.Lock()
    done = {"n": 0}

    async def one(f: dict) -> dict:
        fp = _fingerprint(f)
        async with cache_lock:
            cached = cache.get(fp)
        if cached is not None:
            verdict = cached
        else:
            async with sem:
                await limiter.wait()
                # A 429 is not a transient blip -- the endpoint is telling us the
                # request rate is too high, and 1/2/4s backoff just burns the retry
                # budget at the same rate. Back off hard and for longer on those,
                # keep the quick retries for genuine transients.
                attempts = 8
                for attempt in range(attempts):
                    try:
                        verdict = await verify_finding(f, cfg, memories=[])
                        break
                    except Exception as exc:  # noqa: BLE001
                        msg = str(exc)
                        throttled = "429" in msg or "rate limit" in msg.lower()
                        if attempt == attempts - 1:
                            verdict = {"verdict": None, "confidence": None,
                                       "reasoning": f"ERROR: {type(exc).__name__}: {exc}",
                                       "suggested_fix": None, "model": cfg.get("model"),
                                       "error": True}
                            break
                        await asyncio.sleep(min(60, 15 * (attempt + 1)) if throttled
                                            else 2 ** attempt)
            async with cache_lock:
                cache[fp] = verdict
        done["n"] += 1
        if done["n"] % 25 == 0:
            print(f"  verified {done['n']}/{len(findings)} (unique fps: {len(cache)})", file=sys.stderr)
        return {**f, "ai_verification": verdict}

    return await asyncio.gather(*[one(f) for f in findings])


def _emit_score_shape(verified: list[dict], out: str, sidecar: str):
    """Emit the {file, cwes, verdict} array score_e2e.py consumes + a full sidecar."""
    score_rows = []
    for f in verified:
        v = f.get("ai_verification") or {}
        score_rows.append({
            "file": os.path.basename(f.get("file_path") or ""),
            "cwes": f.get("cwes") or [],
            "verdict": v.get("verdict"),
        })
    with open(out, "w") as fh:
        json.dump(score_rows, fh, indent=2)
    with open(sidecar, "w") as fh:
        json.dump(verified, fh, indent=2)
    print(f"verify: {len(score_rows)} rows -> {out}  (full detail -> {sidecar})")


def cmd_verify(args) -> int:
    cfg = ai_config_from_env()
    if not is_configured(cfg):
        print("error: LLM not configured. Set VYGL_AI_PROVIDER / VYGL_AI_MODEL / "
              "VYGL_AI_API_KEY (see verifier/config.py).", file=sys.stderr)
        return 2
    findings = json.load(open(args.inp))
    print(f"verify: {len(findings)} findings, model={cfg['model']} "
          f"provider={cfg['provider']} concurrency={args.concurrency} rpm={args.rpm}", file=sys.stderr)
    verified = asyncio.run(_verify_all(findings, cfg, args.concurrency, args.rpm))
    _emit_score_shape(verified, args.out, args.out.replace(".json", ".detail.json"))
    return 0


def cmd_all(args) -> int:
    findings = scan_to_findings(args.engine, args.rules, args.src)
    print(f"scan: {len(findings)} findings", file=sys.stderr)
    cfg = ai_config_from_env()
    if not is_configured(cfg):
        print("error: LLM not configured for verify stage.", file=sys.stderr)
        return 2
    verified = asyncio.run(_verify_all(findings, cfg, args.concurrency, args.rpm))
    _emit_score_shape(verified, args.out, args.out.replace(".json", ".detail.json"))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan"); s.add_argument("--engine", default="opengrep"); s.add_argument("--rules", required=True); s.add_argument("--src", required=True); s.add_argument("--out", required=True)
    v = sub.add_parser("verify"); v.add_argument("--in", dest="inp", required=True); v.add_argument("--out", required=True); v.add_argument("--concurrency", type=int, default=4); v.add_argument("--rpm", type=int, default=60)
    a = sub.add_parser("all"); a.add_argument("--engine", default="opengrep"); a.add_argument("--rules", required=True); a.add_argument("--src", required=True); a.add_argument("--out", required=True); a.add_argument("--concurrency", type=int, default=4); a.add_argument("--rpm", type=int, default=60)
    args = ap.parse_args()
    return {"scan": cmd_scan, "verify": cmd_verify, "all": cmd_all}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main() or 0)
