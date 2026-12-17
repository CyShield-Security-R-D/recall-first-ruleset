"""Validate a candidate repair on a supplied example (vygl.repair-validation/1).

Three independent checks, run on a copy of the example with the candidate as its
entrypoint:

    security   exploit-style tests that must fail on the vulnerable version
    behavior   functional tests that must pass on the vulnerable version
    alert      whether the rule still reports the candidate (recorded, not decisive)

The verdict comes from security and behaviour only. A repair that makes the alert
disappear but fails a security test is "insecure"; a correct repair the rule still
reports is "valid" with alert_cleared = false.

This EXECUTES the example's tests against the candidate, so it is limited to the
examples that ship with a spec, runs in a temporary directory with a scrubbed
environment (no credentials) and a timeout, and should be sandboxed further when
candidates come from an untrusted source. It never runs a scanned repository's code.
"""
from __future__ import annotations

import datetime as _dt
import importlib.util
import os
import re
import shutil
import site
import subprocess
import sys
import tempfile

from . import engine as E
from .hashing import sha256_file


def _now() -> str:
    return _dt.datetime.now(_dt.timezone.utc).replace(microsecond=0).isoformat()


def _env(tmp: str) -> dict:
    env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"), "HOME": tmp, "LANG": "C.UTF-8",
           "PYTHONDONTWRITEBYTECODE": "1", "PYTHONUSERBASE": site.getuserbase(),
           "NODE_NO_WARNINGS": "1"}
    return env


def _run_tests(runtime: str, test_file: str, cwd: str, timeout: int) -> dict:
    if runtime == "python":
        mod = os.path.splitext(os.path.basename(test_file))[0]
        cmd = [sys.executable, "-m", "unittest", "-v", mod]
    else:
        node = shutil.which("node")
        if not node:
            return {"status": "error", "detail": "node is not installed"}
        cmd = [node, "--test", "--test-reporter=tap", test_file]
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout,
                           env=_env(cwd))
    except subprocess.TimeoutExpired:
        return {"status": "fail", "detail": f"timed out after {timeout}s", "command": cmd}
    out = (p.stdout or "") + (p.stderr or "")
    if runtime == "python":
        ran = re.search(r"Ran (\d+) tests?", out)
        failed = re.search(r"FAILED \((.*?)\)", out)
        n = int(ran.group(1)) if ran else 0
        nf = sum(int(x) for x in re.findall(r"(?:failures|errors)=(\d+)", failed.group(1))) \
            if failed else 0
    else:
        n = int((re.search(r"^# tests (\d+)", out, re.M) or [0, 0])[1])
        nf = int((re.search(r"^# fail (\d+)", out, re.M) or [0, 0])[1])
    status = "pass" if p.returncode == 0 and n > 0 and nf == 0 else "fail"
    if n == 0:
        status = "fail" if p.returncode else "error"
    return {"status": status, "passed": max(0, n - nf), "failed": nf,
            "detail": out[-1500:], "command": [os.path.basename(c) if i == 0 else c
                                               for i, c in enumerate(cmd)]}


def _requirements_missing(example: dict) -> list[str]:
    if example.get("runtime", "python") == "node":
        return [] if shutil.which("node") else ["node"]
    return [m for m in example.get("requires", []) or [] if importlib.util.find_spec(m) is None]


def _alert(rule_path: str, rule_id: str, target: str, engine_name: str | None) -> dict:
    names = [engine_name] if engine_name else ["opengrep", "semgrep"]
    for n in names:
        try:
            eng = E.identify_engine(n)
        except FileNotFoundError:
            continue
        opts = E.ScanOptions(taint_intrafile=eng.is_opengrep)
        rec = E.scan(eng, E.ConfigSet.from_paths([rule_path]), [target], opts)[
            os.path.abspath(target)]
        if rec["status"] != E.OK:
            return {"status": "error", "detail": f"{eng.name} scan {rec['status']}"}
        hits = [f for f in rec["findings"] if f.get("check_id", "").endswith(rule_id)]
        lines = sorted({f["start"]["line"] for f in hits})
        return {"status": "fail" if hits else "pass",
                "detail": f"{eng.name} {eng.version}: " + (
                    f"rule still reports lines {lines}" if hits else "rule does not report it")}
    return {"status": "not-run", "detail": "no scan engine available"}


def run_example(root: str, spec: dict, example: dict, candidate: str,
                engine_name: str | None = None, timeout: int = 120) -> dict:
    """Run the three checks for one candidate file."""
    missing = _requirements_missing(example)
    exdir = os.path.join(root, example["dir"])
    rec = {"schema": "vygl.repair-validation/1", "example": example["id"], "spec": spec["id"],
           "candidate": {"path": os.path.relpath(os.path.abspath(candidate), root)
                         if os.path.abspath(candidate).startswith(root) else candidate,
                         "sha256": sha256_file(candidate)},
           "checks": {}, "verdict": "error", "alert_cleared": None, "notes": [],
           "created": _now()}
    with tempfile.TemporaryDirectory(prefix="vygl-repair-") as tmp:
        for n in os.listdir(exdir):
            src = os.path.join(exdir, n)
            if os.path.isfile(src) and n not in (example["vulnerable"], example["repaired"]):
                shutil.copy(src, os.path.join(tmp, n))
        shutil.copy(candidate, os.path.join(tmp, example["entrypoint"]))
        runtime = example.get("runtime", "python")
        if missing:
            err = {"status": "error", "detail": "missing test prerequisites: " + ", ".join(missing)}
            rec["checks"]["security"] = rec["checks"]["behavior"] = err
        else:
            rec["checks"]["security"] = _run_tests(runtime, example["security_tests"], tmp,
                                                   timeout)
            rec["checks"]["behavior"] = _run_tests(runtime, example["behavior_tests"], tmp,
                                                   timeout)
        rec["checks"]["alert"] = _alert(os.path.join(root, spec["rule"]), spec["id"],
                                        os.path.join(tmp, example["entrypoint"]), engine_name)
    s, b = rec["checks"]["security"]["status"], rec["checks"]["behavior"]["status"]
    if "error" in (s, b):
        rec["verdict"] = "error"
    elif s == "pass" and b == "pass":
        rec["verdict"] = "valid"
    elif s != "pass" and b == "pass":
        rec["verdict"] = "insecure"
    elif s == "pass":
        rec["verdict"] = "regressed"
    else:
        rec["verdict"] = "insecure-and-regressed"
    a = rec["checks"]["alert"]["status"]
    rec["alert_cleared"] = {"pass": True, "fail": False}.get(a)
    if rec["alert_cleared"] and rec["verdict"] != "valid":
        rec["notes"].append("The alert disappeared but the repair is not valid.")
    if rec["alert_cleared"] is False and rec["verdict"] == "valid":
        rec["notes"].append("The repair is valid but the rule still reports it (see the spec's "
                            "limitations); the alert is not the measure of a repair.")
    return rec


def check_example(root: str, spec: dict, example: dict, engine_name: str | None = None) -> dict:
    """The example itself is sound: the vulnerable version fails security and passes
    behaviour; the reference repair passes both."""
    exdir = os.path.join(root, example["dir"])
    vuln = run_example(root, spec, example, os.path.join(exdir, example["vulnerable"]),
                       engine_name)
    fixed = run_example(root, spec, example, os.path.join(exdir, example["repaired"]),
                        engine_name)
    problems = []
    if vuln["checks"]["security"]["status"] != "fail":
        problems.append("security tests do not fail on the vulnerable version "
                        f"({vuln['checks']['security']['status']})")
    if vuln["checks"]["behavior"]["status"] != "pass":
        problems.append("behaviour tests do not pass on the vulnerable version")
    if fixed["verdict"] != "valid":
        problems.append(f"reference repair verdict is {fixed['verdict']}")
    if vuln["checks"]["alert"]["status"] == "pass":
        problems.append("the rule does not report the vulnerable version")
    return {"id": example["id"], "ok": not problems, "detail": "; ".join(problems) or "sound",
            "vulnerable": {"verdict": vuln["verdict"], "alert_cleared": vuln["alert_cleared"]},
            "repaired": {"verdict": fixed["verdict"], "alert_cleared": fixed["alert_cleared"]}}
