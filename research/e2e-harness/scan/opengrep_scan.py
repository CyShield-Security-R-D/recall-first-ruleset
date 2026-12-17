"""Run opengrep the way Vigil's worker does, and build the SAST finding dict the
AI verifier receives — with the SAME field derivations as
`vigil_shared/engines/opengrep.py` (lines 342-409):

  scan cmd:   opengrep scan --json --taint-intrafile --no-strict -f <rules> <src>
  severity:   ERROR->high, WARNING->medium, INFO->low
  title:      = rule_id (check_id, temp-prefix stripped)
  confidence: "high"  (Vigil hardcodes Confidence.HIGH for SAST)
  file_path:  relpath(result.path, source_dir)
  snippet:    10 lines before/after, capped 2000 chars
  cwes:       parsed from metadata.cwe ("CWE-89: ..." -> 89)
  dataflow_trace: _normalize_dataflow_trace(extra.dataflow_trace)   [vendored verbatim]

The output dict keys match exactly what `_build_user_prompt` reads.
"""
from __future__ import annotations

import json
import os
import re
import subprocess

from scan._vendored_scan import _normalize_dataflow_trace

# Vigil SEVERITY_MAP (opengrep.py:15-20) collapsed to the stored string values.
SEVERITY_MAP = {"ERROR": "high", "WARNING": "medium", "INFO": "low", "INVENTORY": "info"}


def run_opengrep(engine: str, rules_path: str, source_dir: str, timeout: int = 3600) -> list[dict]:
    """Return raw opengrep JSON results. Mirrors the worker invocation
    (opengrep.py:204): scan --json --taint-intrafile --no-strict -f <rules> <src>."""
    # The platform scans a fresh checkout, so it doesn't set --no-git-ignore;
    # here the corpus is often under a gitignored vendor/ path, so add it — it
    # only affects which target FILES are enumerated, not rule matching.
    cmd = [engine, "scan", "--json", "--taint-intrafile", "--no-strict",
           "--no-git-ignore", "-f", rules_path, source_dir]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    # opengrep prints progress to stderr and JSON to stdout.
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError as e:
        raise RuntimeError(f"opengrep produced no JSON (exit {proc.returncode}): "
                           f"{proc.stderr[-500:]}") from e
    return data.get("results", [])


def _strip_temp_prefix(rule_id: str) -> str:
    """Return the clean vygl rule id the platform stores.

    Prod seeds rules into a temp dir, so opengrep emits
    `tmp.vigil-sast-rules-XXXXX.<id>`; Vigil strips that (opengrep.py:350-351) to
    the bare `vygl.<lang>.<cat>.<name>`. A local `-f <dir>` scan instead prefixes
    the dotted relative path (e.g. `rules.java.inject.vygl.java.inject.<name>`).
    Both cases resolve to the same clean id by cutting to the first `vygl.`
    segment — which is exactly what the platform ends up storing."""
    if rule_id.startswith("tmp.vigil-sast-rules-"):
        rule_id = rule_id.split(".", 2)[-1] if rule_id.count(".") >= 2 else rule_id
    # `-f <dir>` path prefix: rule ids are `vygl.<lang>.<cat>.<name>`, so cut to it.
    m = re.search(r"(?:^|\.)(vygl\.[a-z0-9_]+\..+)$", rule_id)
    return m.group(1) if m else rule_id


def _build_snippet(result: dict, start_line, end_line) -> str:
    """10 lines before/after, cap 2000 — verbatim logic of opengrep.py:358-375."""
    snippet = result.get("extra", {}).get("lines", "")
    abs_file = result.get("path", "")
    if abs_file and os.path.isfile(abs_file) and start_line:
        try:
            with open(abs_file, encoding="utf-8", errors="ignore") as f:
                all_lines = f.readlines()
            ctx_start = max(0, start_line - 1 - 10)
            ctx_end = min(len(all_lines), (end_line or start_line) + 10)
            snippet = "".join(all_lines[ctx_start:ctx_end])
        except OSError:
            pass
    return snippet[:2000]


def _parse_cwes(meta: dict) -> list[int]:
    cwes: list[int] = []
    for cwe in meta.get("cwe", []):
        if isinstance(cwe, str) and "CWE-" in cwe:
            try:
                cwes.append(int(cwe.split("CWE-")[1].split(":")[0]))
            except (ValueError, IndexError):
                pass
    return cwes


def result_to_finding(result: dict, source_dir: str) -> dict:
    """opengrep JSON result -> the finding dict the AI verifier consumes.

    Keys are exactly those read by verifier.prompts.build_user_prompt for SAST.
    """
    extra = result.get("extra", {})
    meta = extra.get("metadata", {})
    start_line = result.get("start", {}).get("line")
    end_line = result.get("end", {}).get("line")
    rule_id = _strip_temp_prefix(result.get("check_id", "unknown"))
    file_path = os.path.relpath(result.get("path", ""), source_dir)
    message = extra.get("message", "")

    dataflow = _normalize_dataflow_trace(extra.get("dataflow_trace"), source_dir)

    finding = {
        "rule_id_external": rule_id,
        "title": rule_id,  # Vigil sets title=rule_id for SAST
        "scan_type": "sast",
        "severity": SEVERITY_MAP.get(extra.get("severity", "INFO"), "low"),
        "confidence": "high",  # Vigil hardcodes Confidence.HIGH for SAST
        "file_path": file_path,
        "start_line": start_line,
        "end_line": end_line,
        "cwes": _parse_cwes(meta),
        "description": message or meta.get("description") or "",
        "snippet": _build_snippet(result, start_line, end_line),
    }
    if dataflow:
        finding["dataflow_trace"] = dataflow
    return finding


def scan_to_findings(engine: str, rules_path: str, source_dir: str) -> list[dict]:
    results = run_opengrep(engine, rules_path, source_dir)
    return [result_to_finding(r, source_dir) for r in results]
