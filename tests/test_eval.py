"""M4: the investigation-evaluation runner, scoring and statistics.

Offline providers exercise plumbing only; nothing here measures a model.
"""
import json
import os
import shutil
import subprocess
import sys

import pytest
import yaml

from conftest import REPO
from vygl_rules import contracts
from vygl_rules.eval import investigation as I
from vygl_rules.providers import (ModelRequest, ProviderError, RecordingProvider,
                                  ReplayProvider, ScriptedProvider)

CASES = ["benchmark/eval/cases/demo.yaml", "benchmark/eval/cases/dev.yaml"]
CONFIGS = sorted(os.listdir(os.path.join(REPO, "benchmark/eval/configs")))


# ------------------------------------------------------------------ contracts

@pytest.mark.parametrize("path", CASES)
def test_case_sets_validate(path):
    doc = I.load_cases(os.path.join(REPO, path))
    assert doc["cases"]


@pytest.mark.parametrize("name", CONFIGS)
def test_configs_validate(name):
    cfg = I.load_config(os.path.join(REPO, "benchmark/eval/configs", name))
    assert os.path.isfile(os.path.join(REPO, cfg["cases"]))


def _case(**over):
    c = {"id": "c1", "project": "p1",
         "source": {"repo": None, "commit": None, "side": "none", "tree": "x",
                    "tree_kind": "fixture"},
         "locator": {"rule": "vygl.python.flask.sql-injection", "path": "a.py", "line": 1},
         "truth": {"status": "vulnerable", "basis": "b", "resolvable": True,
                   "expected_verdict": "vulnerable"},
         "adjudication": {"kind": "human", "by": "x", "date": "d", "disputed": False},
         "exposure": {"collected": "d", "public": False, "labels_seen_by": [], "note": ""}}
    for k, v in over.items():
        c[k] = {**c[k], **v} if isinstance(v, dict) else v
    return c


def _set(cases, purpose="held-out"):
    return {"schema": "vygl.eval-cases/1", "id": "t", "purpose": purpose, "created": "d",
            "description": "", "cases": cases}


def test_case_contract_ties_expected_verdict_to_resolvability():
    assert not contracts.errors(_set([_case()]))
    bad = _case(truth={"resolvable": True, "expected_verdict": None})
    assert contracts.errors(_set([bad]))
    bad = _case(truth={"resolvable": False, "expected_verdict": "vulnerable"})
    assert contracts.errors(_set([bad]))
    bad = _case(truth={"resolvable": None, "expected_verdict": "unresolved"})
    assert contracts.errors(_set([bad]))
    ok = _case(truth={"resolvable": False, "expected_verdict": "unresolved"})
    assert not contracts.errors(_set([ok]))


def test_held_out_sets_must_be_disjoint_full_and_human_adjudicated():
    dev_repo = I.load_cases(os.path.join(REPO, "benchmark/eval/cases/dev.yaml"))["cases"][0]
    bad = _case(source={"repo": dev_repo["source"]["repo"], "commit": "a" * 40,
                        "side": "vulnerable", "tree": None, "tree_kind": "sparse"},
                adjudication={"kind": "derived"})
    issues = I.check_cases(_set([bad]), REPO)
    assert any("development corpus" in i for i in issues)
    assert any("full trees" in i for i in issues)
    assert any("human adjudication" in i for i in issues)
    good = _case(source={"repo": "https://example.org/new/project", "commit": "b" * 40,
                         "side": "vulnerable", "tree": None, "tree_kind": "full"})
    assert I.check_cases(_set([good]), REPO) == []
    # development and demonstration sets are not held to held-out constraints
    assert I.check_cases(_set([bad], purpose="development"), REPO) == []


def test_model_arms_need_a_provider(tmp_path):
    p = tmp_path / "c.yaml"
    cfg = yaml.safe_load(open(os.path.join(REPO, "benchmark/eval/configs/dev-deterministic.yaml")))
    cfg["arms"] = ["A", "E"]
    p.write_text(yaml.safe_dump(cfg))
    with pytest.raises(contracts.ContractError):
        I.load_config(str(p))


def test_eval_contracts_do_not_change_pack_identity():
    names = [os.path.basename(f) for f in contracts.contract_files()]
    assert not [n for n in names if n.startswith("eval-")]


def test_dev_cases_are_regenerated_identically(tmp_path):
    out = tmp_path / "dev.yaml"
    subprocess.run([sys.executable, "benchmark/eval/build_dev_cases.py", "--created",
                    "2026-09-23", "--out", str(out)], cwd=REPO, check=True,
                   capture_output=True, timeout=300)
    new = yaml.safe_load(out.read_text())
    old = yaml.safe_load(open(os.path.join(REPO, "benchmark/eval/cases/dev.yaml")))
    assert new == old


def test_dev_cases_carry_no_labels_into_model_visible_fields():
    doc = I.load_cases(os.path.join(REPO, "benchmark/eval/cases/dev.yaml"))
    for c in doc["cases"]:
        assert c["truth"]["expected_verdict"] is None      # not adjudicated
        assert c["adjudication"]["kind"] == "derived"
        assert c["refs"]["cve"] not in c["locator"]["path"]
        assert I.tree_name(c["source"]["repo"], c["source"]["commit"]).startswith("t-")


# ------------------------------------------------------------------ statistics

def test_mcnemar_exact():
    assert I.mcnemar_exact(0, 0) == 1.0
    assert I.mcnemar_exact(0, 5) == pytest.approx(0.0625)
    assert I.mcnemar_exact(5, 0) == pytest.approx(0.0625)
    assert I.mcnemar_exact(2, 8) == pytest.approx(0.109375)


def test_holm_is_monotone_and_capped():
    adj = I.holm({"a": 0.01, "b": 0.04, "c": 0.03})
    assert adj == {"a": 0.03, "c": 0.06, "b": 0.06}
    assert I.holm({"x": 0.9, "y": 0.8}) == {"y": 1.0, "x": 1.0}


def test_sample_size_matches_protocol_table():
    assert round(I.required_n(0.15)) == 102
    assert round(I.required_n(0.10)) == 233
    assert I.mde(102) == pytest.approx(0.15, abs=0.002)
    assert I.mde(0) is None


def test_wilson_interval():
    assert I.wilson(0, 0) is None
    lo, hi = I.wilson(15, 17)
    assert 0.6 < lo < 0.7 and 0.96 < hi < 0.97


def test_cluster_bootstrap_needs_two_projects_and_is_seeded():
    assert I.cluster_bootstrap([("p", 1, 0), ("p", 0, 0)]) is None
    rows = [(f"p{i % 5}", float(i % 3 == 0), float(i % 4 == 0)) for i in range(40)]
    assert I.cluster_bootstrap(rows, n=500) == I.cluster_bootstrap(rows, n=500)


# ------------------------------------------------------------------ scoring

def _o(case, arm, rep, verdict, status="completed", error=None):
    return {"case": case, "arm": arm, "repeat": rep, "project": "p-" + case,
            "status": status, "error": error, "verdict": verdict, "lean": "none"}


def test_majority_and_ties():
    assert I._majority([_o("c", "A", 1, "vulnerable")]) == "vulnerable"
    reps = [_o("c", "A", 1, "vulnerable"), _o("c", "A", 2, "unresolved"),
            _o("c", "A", 3, "vulnerable")]
    assert I._majority(reps) == "vulnerable"
    tie = [_o("c", "A", 1, "vulnerable"), _o("c", "A", 2, "unresolved")]
    assert I._majority(tie) == "no-majority"
    err = [_o("c", "A", 1, None, "error", "timeout"), _o("c", "A", 2, None, "error", "timeout"),
           _o("c", "A", 3, "vulnerable")]
    assert I._majority(err) == "error"


def test_case_results_primary_and_secondary():
    cases = [
        _case(id="v1"),                                                   # vulnerable
        _case(id="v2"),
        _case(id="n1", truth={"status": "not_vulnerable", "expected_verdict": "not_vulnerable"}),
        _case(id="u1", truth={"status": "not_vulnerable", "resolvable": False,
                              "expected_verdict": "unresolved"}),
        _case(id="d1", truth={"resolvable": None, "expected_verdict": None}),  # derived only
    ]
    outs = [_o("v1", "A", 1, "vulnerable"), _o("v2", "A", 1, "not_vulnerable"),
            _o("n1", "A", 1, "vulnerable"), _o("u1", "A", 1, "unresolved"),
            _o("d1", "A", 1, "not_applicable")]
    res = I.case_results(cases, outs, ["A"])
    assert res[("v1", "A")]["correct"] is True
    assert res[("v2", "A")]["correct"] is False and res[("v2", "A")]["wrong_dismissal"]
    assert res[("n1", "A")]["unsupported_vulnerable"]
    assert res[("u1", "A")]["correct"] is True            # correct abstention
    assert res[("d1", "A")]["correct"] is None            # not adjudicated ...
    assert res[("d1", "A")]["wrong_dismissal"]            # ... but a wrong dismissal counts
    s = I.arm_summary("A", list(res.values()), outs)
    assert s["primary"]["adjudicated"] == 4 and s["primary"]["correct"] == 2
    assert s["wrong_dismissals"]["count"] == 2 and s["wrong_dismissals"]["of_vulnerable"] == 3
    assert s["unsupported_vulnerable"]["count"] == 1
    assert s["primary"]["correct_abstentions"] == 1


def test_operational_failures_stay_in_the_denominator():
    cases = [_case(id="v1"), _case(id="v2")]
    outs = [_o("v1", "A", 1, "vulnerable"),
            _o("v2", "A", 1, None, "operational", "finding-not-reproduced")]
    res = I.case_results(cases, outs, ["A"])
    s = I.arm_summary("A", list(res.values()), outs)
    assert s["primary"]["adjudicated"] == 2 and s["primary"]["correct"] == 1
    assert s["completion"]["operational"] == 1


def test_decision_rule():
    base = {"p": 0.001, "p_holm": 0.004, "diff": 0.2, "ci95": (0.1, 0.3),
            "wrong_dismissal": {"a": 1, "b": 1, "diff": 0.0, "ci95": (-0.01, 0.01)}}
    assert I.decide(base) == "better"
    assert I.decide({**base, "diff": 0.05, "ci95": (-0.02, 0.08)}) == "no useful improvement"
    worse_wd = {**base, "wrong_dismissal": {"a": 3, "b": 0, "diff": 0.1, "ci95": (0.0, 0.2)}}
    assert I.decide(worse_wd) == "inconclusive"
    assert I.decide({**base, "p_holm": 0.2}) == "inconclusive"
    assert I.decide({"p": None, "decision": "not evaluable: no adjudicated cases"}) \
        .startswith("not evaluable")


def test_demonstration_and_offline_runs_never_yield_a_decision():
    rec = {"cases": {"purpose": "demonstration"}, "provider_kind": "authored"}
    assert "demonstration" in I.not_a_measurement(rec)
    assert I.not_a_measurement({"cases": {"purpose": "held-out"},
                                "provider_kind": "anthropic"}) is None
    assert "subset" in I.not_a_measurement({"cases": {"purpose": "held-out", "subset": ["x"]},
                                            "provider_kind": "anthropic"})


# ------------------------------------------------------------------ providers

def test_guard_refuses_case_metadata_and_applies_token_budget():
    seen = []
    g = I.Guard(ScriptedProvider(lambda r: seen.append(r.max_tokens) or "{}"), 1234)
    g.forbidden = [("case id", "dev-0042")]
    g.complete(ModelRequest(system="s", user="u"))
    assert seen == [1234]
    with pytest.raises(ProviderError) as e:
        g.complete(ModelRequest(system="s", user="see dev-0042"))
    assert e.value.kind == "configuration"


def test_replay_serves_repeats_in_recorded_order(tmp_path):
    answers = iter(["one", "two"])
    rec = str(tmp_path / "r.jsonl")
    p = RecordingProvider(ScriptedProvider(lambda r: next(answers)), rec)
    req = ModelRequest(system="s", user="u")
    assert [p.complete(req).text for _ in range(2)] == ["one", "two"]
    rp = ReplayProvider(rec)
    assert [rp.complete(req).text for _ in range(2)] == ["one", "two"]
    with pytest.raises(ProviderError) as e:
        rp.complete(req)
    assert e.value.kind == "no-recorded-response"


# ------------------------------------------------------------------ end to end

def _structured_vulnerable(req: ModelRequest) -> str:
    """A scripted responder that claims every condition from cited evidence."""
    import re
    ev = sorted(set(re.findall(r'<evidence id="(ev-\d+)"', req.user)))
    refs = sorted(set(re.findall(r"^- ([a-z-]+#[a-z-]+)", req.user, re.M)))
    if req.schema and "conditions" in req.schema.get("properties", {}):
        return json.dumps({"conditions": [{"ref": r, "status": "established",
                                           "evidence": ev[:1], "quote": "",
                                           "rationale": "scripted"} for r in refs],
                           "mitigations": [], "verdict": "vulnerable", "missing_context": [],
                           "confidence": "low", "rationale": "scripted"})
    return json.dumps({"verdict": "vulnerable", "evidence": ev[:1], "quote": "",
                       "confidence": "low", "rationale": "scripted"})


@pytest.mark.engine
def test_all_arms_run_end_to_end_with_a_scripted_provider(tmp_path):
    if not shutil.which("opengrep"):
        pytest.skip("opengrep not on PATH")
    cfg = yaml.safe_load(open(os.path.join(REPO, "benchmark/eval/configs/demo-authored.yaml")))
    cfg.update({"id": "demo-scripted", "arms": ["A", "B", "C", "D", "E"], "repeats": 2,
                "provider": {"kind": "authored"}})
    p = tmp_path / "cfg.yaml"
    p.write_text(yaml.safe_dump(cfg))
    only = ["demo-001", "demo-002", "demo-013"]
    out = str(tmp_path / "run")
    rec = I.run(str(p), REPO, out, ScriptedProvider(_structured_vulnerable), only=only)
    assert rec["model_calls"] == 3 * 4 * 2 and not rec["operational_failures"]
    assert rec["provider_kind"] == "scripted"
    s = I.score(out)
    assert set(s["arms"]) == {"A", "B", "C", "D", "E"}
    for c in s["comparisons"]:
        assert c["decision"].startswith("none:")          # scripted and a subset
    outs = [json.loads(line) for line in open(os.path.join(out, "outcomes.jsonl"))]
    strat = {(o["case"], o["arm"]): o["evidence"]["strategy"] for o in outs}
    assert strat[("demo-001", "C")] == "generic" and strat[("demo-001", "D")] == "fixed-local"
    v = {(o["case"], o["arm"]): o["verdict"] for o in outs if o["repeat"] == 1}
    assert v[("demo-001", "E")] == "unresolved"
    assert all(o["status"] == "completed" for o in outs)
    report = open(os.path.join(out, "report.md")).read()
    assert "No model was evaluated" in report and "`scripted` provider" in report


@pytest.mark.engine
def test_unreproduced_finding_is_an_operational_failure(tmp_path):
    if not shutil.which("opengrep"):
        pytest.skip("opengrep not on PATH")
    doc = I.load_cases(os.path.join(REPO, "benchmark/eval/cases/demo.yaml"))
    doc["cases"] = [dict(doc["cases"][0], locator={**doc["cases"][0]["locator"], "line": 3})]
    cp = tmp_path / "cases.yaml"
    cp.write_text(yaml.safe_dump(doc))
    cfg = yaml.safe_load(open(os.path.join(REPO, "benchmark/eval/configs/dev-deterministic.yaml")))
    cfg["cases"] = os.path.relpath(str(cp), REPO)
    p = tmp_path / "cfg.yaml"
    p.write_text(yaml.safe_dump(cfg))
    out = str(tmp_path / "run")
    rec = I.run(str(p), REPO, out)
    assert rec["operational_failures"] == {"finding-not-reproduced": 1}
    s = I.score(out)
    assert s["arms"]["E"]["primary"]["adjudicated"] == 1
    assert s["arms"]["E"]["primary"]["correct"] == 0
