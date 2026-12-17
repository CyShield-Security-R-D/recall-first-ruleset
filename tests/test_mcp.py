"""The agent-protocol wrapper exposes the same implementation (no separate knowledge)."""
import json
import os
import shutil
import subprocess
import sys

import pytest

from conftest import REPO


def _session(msgs, workspace):
    p = subprocess.run([sys.executable, "-m", "vygl_rules", "serve", "--workspace", workspace],
                       input="\n".join(json.dumps(m) for m in msgs) + "\n", cwd=REPO,
                       capture_output=True, text=True, timeout=900)
    return [json.loads(line) for line in p.stdout.splitlines() if line.strip()]


def _call(i, name, **args):
    return {"jsonrpc": "2.0", "id": i, "method": "tools/call",
            "params": {"name": name, "arguments": args}}


def test_handshake_and_tool_list():
    out = _session([{"jsonrpc": "2.0", "id": 1, "method": "initialize",
                     "params": {"protocolVersion": "2025-06-18",
                                "clientInfo": {"name": "test-agent", "version": "1"}}},
                    {"jsonrpc": "2.0", "method": "notifications/initialized"},
                    {"jsonrpc": "2.0", "id": 2, "method": "tools/list"}], REPO)
    assert out[0]["result"]["serverInfo"]["name"] == "vygl-rules"
    names = {t["name"] for t in out[1]["result"]["tools"]}
    assert {"discover_rules", "scan", "collect_evidence", "assess_claim",
            "validate_repair"} <= names


def test_paths_outside_the_workspace_are_refused(tmp_path):
    out = _session([_call(1, "discover_rules", target="/etc")], str(tmp_path))
    assert out[0]["result"]["isError"] and "outside the workspace" in \
        out[0]["result"]["content"][0]["text"]


@pytest.mark.engine
def test_agent_flow_normalises_an_unsupported_claim():
    if not shutil.which("opengrep"):
        pytest.skip("opengrep not on PATH")
    app = os.path.join("examples", "apps", "fastapi-links")
    out = _session([_call(1, "scan", target=app)], REPO)
    findings = out[0]["result"]["structuredContent"]["findings"]
    fid = next(f["id"] for f in findings if f["location"].endswith(":21"))
    claim = {"conditions": [], "mitigations": [], "verdict": "not_vulnerable",
             "missing_context": [], "confidence": "high",
             "rationale": "Looks fine to me."}
    out = _session([_call(1, "scan", target=app), _call(2, "assess_claim", finding_id=fid,
                                                         claim=claim)], REPO)
    a = out[1]["result"]["structuredContent"]
    assert a["verdict"] == "unresolved" and a["lean"] == "not_vulnerable"
    assert a["identity"]["assessor"]["provider"] == "mcp-client"
