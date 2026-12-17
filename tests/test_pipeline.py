"""M3: the three usage modes, end to end, on the real engine (skipped without one).

The demo apps' expected outcomes live in examples/apps/<app>/expected.yaml. The
'authored' provider replays hand-written responses (not model output): these tests
check plumbing and normalisation, not model efficacy.
"""
import json
import os
import shutil
import subprocess
import sys

import pytest
import yaml

from conftest import REPO

pytestmark = pytest.mark.engine
APPS = ["flask-shop", "fastapi-links", "node-api"]


def _need_engine():
    if not shutil.which("opengrep"):
        pytest.skip("opengrep not on PATH")


def cli(*args, check=True):
    p = subprocess.run([sys.executable, "-m", "vygl_rules", *args], cwd=REPO,
                       capture_output=True, text=True, timeout=900)
    if check and p.returncode != 0:
        raise AssertionError(f"{args}: exit {p.returncode}\n{p.stderr[-2000:]}")
    return p


def _key(f):
    return f"{f['rule']['id']}@{f['location']['path']}:{f['location']['start']}"


def _verdicts(out):
    scan = json.load(open(os.path.join(out, "scan.json")))
    asm = json.load(open(os.path.join(out, "assessments.json")))
    got = {}
    for f in scan["findings"]:
        a = asm[f["id"]]
        v = a["verdict"] if a["status"] == "completed" else f"error:{a['error']['kind']}"
        if a.get("lean") not in (None, "none"):
            v += f" (lean {a['lean']})"
        got[_key(f)] = v
    return scan, asm, got


@pytest.mark.parametrize("app", APPS)
def test_scanner_plus_ai_mode(app, tmp_path):
    """Mode 1: scan -> evidence -> assessment -> report, verdicts linked to evidence."""
    _need_engine()
    exp = yaml.safe_load(open(os.path.join(REPO, "examples/apps", app, "expected.yaml")))
    out = str(tmp_path / "authored")
    cli("investigate", f"examples/apps/{app}", "--pack", "reviewed", "--provider", "authored",
        "--responses", f"examples/apps/{app}/authored-responses.yaml", "-o", out)
    scan, asm, got = _verdicts(out)
    ids = [f["id"] for f in scan["findings"]]
    assert len(ids) == len(set(ids)), "finding ids must be unique (engine duplicates merged)"
    assert got == {k: v["authored"] for k, v in exp["findings"].items()}
    report = open(os.path.join(out, "report.md")).read()
    assert "Condition" in report and "Missing information" in report or app != "flask-shop"
    for a in asm.values():  # every cited evidence id exists in the finding's bundle
        ev = json.load(open(os.path.join(out, "evidence.json")))[a["finding"]]
        ids = {it["id"] for it in ev["items"]}
        for c in a["conditions"]:
            assert set(c["evidence"]) <= ids
    out2 = str(tmp_path / "deterministic")
    cli("investigate", f"examples/apps/{app}", "--pack", "reviewed", "-o", out2)
    _, _, got2 = _verdicts(out2)
    assert got2 == {k: v["deterministic"] for k, v in exp["findings"].items()}
    sarif = json.load(open(os.path.join(out, "results.sarif")))
    assert sarif["version"] == "2.1.0" and len(sarif["runs"][0]["results"]) == len(got)


def test_verifier_mode_provider_failures_are_errors(tmp_path):
    """Mode 3: an unavailable model and a missing recording are operational errors."""
    _need_engine()
    out = str(tmp_path / "o")
    cli("investigate", "examples/apps/fastapi-links", "--pack", "reviewed", "--provider",
        "openai-compatible", "--model", "m", "--base-url", "http://127.0.0.1:9", "-o", out)
    _, asm, got = _verdicts(out)
    assert set(got.values()) == {"error:provider-unavailable"}
    rec = tmp_path / "empty.jsonl"
    rec.write_text('{"type": "header", "provider": "none", "model": "none"}\n')
    out = str(tmp_path / "r")
    cli("investigate", "examples/apps/fastapi-links", "--pack", "reviewed", "--provider",
        "replay", "--responses", str(rec), "-o", out)
    _, _, got = _verdicts(out)
    assert set(got.values()) == {"error:no-recorded-response"}


def test_agent_mode_discover_inspect_scan_investigate_repair(tmp_path):
    """Mode 2: an agent discovers applicable rules, runs them, investigates a match,
    and validates candidate repairs -- all through the same interfaces."""
    _need_engine()
    disc = json.loads(cli("discover", "examples/apps/flask-shop", "--pack", "reviewed").stdout)
    applicable = [r["rule"] for r in disc["rules"] if r["applies"]]
    assert "vygl.python.flask.sql-injection" in applicable
    assert "vygl.typescript.pg.query-injection" not in applicable
    spec = json.loads(cli("inspect", "vygl.python.flask.sql-injection").stdout)
    assert spec["spec"]["repair"]["examples"]
    scan = str(tmp_path / "scan.json")
    cli("scan", "examples/apps/flask-shop", "--rules", ",".join(applicable), "-o", scan)
    findings = json.load(open(scan))["findings"]
    assert findings and all(f["rule"]["id"] in applicable for f in findings)
    ev = str(tmp_path / "ev.json")
    cli("evidence", scan, "--finding", findings[0]["id"], "-o", ev)
    assert list(json.load(open(ev))) == [findings[0]["id"]]
    ex = "examples/repairs/python-flask-sql-injection"
    for cand, verdict, code in (("repaired.py", "valid", 0),
                                ("candidates/evasive.py", "insecure", 3),
                                ("candidates/regressed.py", "regressed", 3)):
        p = cli("validate-repair", "vygl.python.flask.sql-injection", "--candidate",
                f"{ex}/{cand}", check=False)
        assert p.returncode == code, p.stderr
        assert json.loads(p.stdout)["verdict"] == verdict


def test_broken_scanner_is_reported_not_silent(tmp_path):
    fake = os.path.join(REPO, "tests", "fake_engine", "opengrep")
    env = dict(os.environ, FAKE_ENGINE_MODE="crash")
    p = subprocess.run([sys.executable, "-m", "vygl_rules", "scan", "examples/apps/flask-shop",
                        "--pack", "reviewed", "--engine", fake, "--strict"], cwd=REPO,
                       capture_output=True, text=True, env=env, timeout=300)
    assert p.returncode == 2
    assert "incomplete scan" in p.stderr
    assert json.loads(p.stdout)["complete"] is False
