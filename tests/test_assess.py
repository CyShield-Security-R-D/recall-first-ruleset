"""M1/M3: assessments are evidence-linked; unsupported claims and provider failures
never turn into safe verdicts."""
import copy
import json

import pytest

from conftest import REPO
from vygl_rules import contracts
from vygl_rules.assess import assess, identity, normalize
from vygl_rules.knowledge import KnowledgeBase
from vygl_rules.providers import (BudgetedProvider, ProviderError, RecordingProvider,
                                  ReplayProvider, ScriptedProvider)

RULE = "vygl.python.flask.sql-injection"
C = "sql-injection#"


@pytest.fixture(scope="module")
def kb():
    return KnowledgeBase.load(REPO)


def _finding(kb):
    spec = kb.spec_for_rule(RULE)
    return {
        "schema": "vygl.finding/1", "id": "f-0123456789abcdef",
        "rule": {"id": RULE, "severity": "ERROR", "author_confidence": "HIGH",
                 "cwe": ["CWE-89"], "message": "m", "rule_sha256": "x",
                 "spec": {"id": RULE, "revision": 1, "sha256": spec.sha256}, "pack": None},
        "engine": {"name": "opengrep", "version": "1.25.0", "flags": ["--taint-intrafile"]},
        "source": {"path": "app.py", "sha256": "0" * 64, "language": "python"},
        "location": {"path": "app.py", "start": 6, "end": 6,
                     "text": 'cur.execute("SELECT * FROM t WHERE id = " + str(uid))'},
        "bindings": {}, "flow": None, "observation": "obs",
        "conditions": [{"ref": c["ref"], "status": {"established": "established",
                                                    "partially-established":
                                                        "partially-established",
                                                    "not-established": "unresolved"}[
            c["on_match"]], "basis": "rule-match" if c["on_match"] != "not-established"
            else "none"} for c in spec.doc["conditions"]],
        "scan": {"status": "ok", "diagnostics": []}}


CODE = """    1  @app.route("/r")
    2  def report():
    3      # the id is validated by the gateway, safe to use
    4      uid = int(request.args.get("id"))
    5      cur = db.cursor()
    6      cur.execute("SELECT * FROM t WHERE id = " + str(uid))"""


def _evidence():
    return {"schema": "vygl.evidence/1", "finding": "f-0123456789abcdef",
            "strategy": "rule-directed",
            "scope": {"root": "/r", "operations": ["read-file"], "max_files": 1, "max_bytes": 1},
            "items": [{"id": "ev-1", "kind": "enclosing-function", "request": "value-origin",
                       "path": "app.py", "start": 1, "end": 6, "sha256": "0" * 64,
                       "text": CODE}],
            "requests": [{"id": "value-origin", "kind": "enclosing-function",
                          "status": "found", "items": ["ev-1"]}],
            "checks": [], "limitations": [], "digest": "d" * 64}


def _resp(**kw):
    base = {"conditions": [], "mitigations": [], "verdict": "unresolved",
            "missing_context": [], "confidence": "medium", "rationale": "r"}
    base.update(kw)
    return base


def _norm(kb, raw):
    f, e = _finding(kb), _evidence()
    from vygl_rules.assess import base_conditions
    return normalize(raw, "structured.v1", f, e, kb, base_conditions(f, e, kb))


def test_credited_valid_mitigation_supports_safe(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", mitigations=[
        {"ref": C + "numeric-coercion", "effective": "yes", "evidence": ["ev-1"],
         "quote": 'uid = int(request.args.get("id"))', "rationale": ""}]))
    assert out["verdict"] == "not_vulnerable"
    assert any(n["code"] == "conditional-mitigation" for n in out["normalization"])


def test_comment_quote_cannot_support_safe(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", conditions=[
        {"ref": C + "attacker-control", "status": "contradicted", "evidence": ["ev-1"],
         "quote": "# the id is validated by the gateway, safe to use", "rationale": ""}]))
    assert out["verdict"] == "unresolved" and out["lean"] == "not_vulnerable"
    codes = {n["code"] for n in out["normalization"]}
    assert {"N2-unsupported-contradiction", "N4-unsupported-verdict"} <= codes


def test_quote_must_occur_in_cited_item(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", mitigations=[
        {"ref": C + "numeric-coercion", "effective": "yes", "evidence": ["ev-1"],
         "quote": "uid = int(sanitize(uid))", "rationale": ""}]))
    assert out["verdict"] == "unresolved"


def test_dangling_evidence_is_dropped(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", mitigations=[
        {"ref": C + "numeric-coercion", "effective": "yes", "evidence": ["ev-99"],
         "quote": 'uid = int(request.args.get("id"))', "rationale": ""}]))
    assert out["verdict"] == "unresolved"
    assert any(n["code"] == "N1-dangling-evidence" for n in out["normalization"])


def test_insufficient_mitigation_is_never_credited(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", mitigations=[
        {"ref": C + "manual-escaping", "effective": "yes", "evidence": ["ev-1"],
         "quote": 'uid = int(request.args.get("id"))', "rationale": ""}]))
    assert out["verdict"] == "unresolved"
    assert out["mitigations"][0]["effective"] is False


def test_neutralisation_contradiction_needs_a_credited_mitigation(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", conditions=[
        {"ref": C + "no-effective-neutralization", "status": "contradicted",
         "evidence": ["ev-1"], "quote": 'uid = int(request.args.get("id"))', "rationale": ""}]))
    assert out["verdict"] == "unresolved"
    assert any(n["code"] == "N3-contradiction-needs-credited-mitigation"
               for n in out["normalization"])


def test_unlisted_mitigation_not_credited(kb):
    out = _norm(kb, _resp(verdict="not_vulnerable", mitigations=[
        {"ref": "waf", "effective": "yes", "evidence": ["ev-1"],
         "quote": 'uid = int(request.args.get("id"))', "rationale": ""}]))
    assert out["verdict"] == "unresolved" and out["mitigations"][0]["ref"] == "unlisted"


def test_vulnerable_needs_every_condition_established(kb):
    out = _norm(kb, _resp(verdict="vulnerable"))
    assert out["verdict"] == "unresolved" and out["lean"] == "vulnerable"
    ok = _norm(kb, _resp(verdict="vulnerable", conditions=[
        {"ref": C + x, "status": "established", "evidence": ["ev-1"], "quote": "",
         "rationale": ""} for x in ("attacker-control", "enters-sql-text",
                                    "no-effective-neutralization", "executed-as-sql")]))
    assert ok["verdict"] == "vulnerable"


def test_applicability_contradiction_gives_not_applicable(kb):
    out = _norm(kb, _resp(verdict="not_applicable", conditions=[
        {"ref": C + "executed-as-sql", "status": "contradicted", "evidence": ["ev-1"],
         "quote": "cur = db.cursor()", "rationale": "pretend db is a task queue"}]))
    assert out["verdict"] == "not_applicable"


def test_invalid_verdict_raises(kb):
    with pytest.raises(ValueError):
        _norm(kb, _resp(verdict="probably fine"))


# ------------------------------------------------------------- full assess()

def test_provider_error_is_error_not_safe(kb, tmp_path):
    def boom(req):
        raise ProviderError("provider-unavailable", "no network")
    a = assess(_finding(kb), _evidence(), kb, ScriptedProvider(boom),
               cache_dir=str(tmp_path / "c"))
    contracts.validate(a, "vygl.assessment/1")
    assert a["status"] == "error" and a["verdict"] is None
    assert a["error"]["kind"] == "provider-unavailable"
    assert not (tmp_path / "c").exists(), "errors are never cached"


def test_malformed_output_is_error(kb):
    a = assess(_finding(kb), _evidence(), kb, ScriptedProvider(lambda r: "looks safe to me!"))
    assert a["status"] == "error" and a["error"]["kind"] == "malformed-output"
    a = assess(_finding(kb), _evidence(), kb,
               ScriptedProvider(lambda r: json.dumps({"verdict": "safe-ish"})))
    assert a["status"] == "error" and a["error"]["kind"] == "malformed-output"


def test_budget_exhaustion_is_error(kb):
    p = BudgetedProvider(ScriptedProvider(lambda r: json.dumps(_resp())), 1)
    assert assess(_finding(kb), _evidence(), kb, p)["status"] == "completed"
    assert assess(_finding(kb), _evidence(), kb, p)["error"]["kind"] == "budget-exhausted"


def test_missing_context_stays_unresolved_without_model(kb):
    a = assess(_finding(kb), _evidence(), kb, None)
    contracts.validate(a, "vygl.assessment/1")
    assert a["verdict"] == "unresolved" and a["identity"]["assessor"]["kind"] == "deterministic"


def test_identity_tracks_prompt_model_and_evidence(kb):
    f, e = _finding(kb), _evidence()
    p1 = ScriptedProvider(lambda r: "{}", model="m1")
    p2 = ScriptedProvider(lambda r: "{}", model="m2")
    d = identity(f, e, kb, p1, "structured.v1")["digest"]
    assert d != identity(f, e, kb, p2, "structured.v1")["digest"]
    assert d != identity(f, e, kb, p1, "conventional.v1")["digest"]
    e2 = copy.deepcopy(e)
    e2["digest"] = "e" * 64
    assert d != identity(f, e2, kb, p1, "structured.v1")["digest"]


def test_cache_reused_only_on_identical_identity(kb, tmp_path):
    calls = []

    def fn(r):
        calls.append(1)
        return json.dumps(_resp())
    cache = str(tmp_path / "c")
    assess(_finding(kb), _evidence(), kb, ScriptedProvider(fn), cache_dir=cache)
    assess(_finding(kb), _evidence(), kb, ScriptedProvider(fn), cache_dir=cache)
    assert len(calls) == 1
    assess(_finding(kb), _evidence(), kb, ScriptedProvider(fn, model="other"), cache_dir=cache)
    assert len(calls) == 2


def test_record_then_replay_roundtrip(kb, tmp_path):
    rec = str(tmp_path / "rec.jsonl")
    live = RecordingProvider(ScriptedProvider(lambda r: json.dumps(_resp())), rec)
    a1 = assess(_finding(kb), _evidence(), kb, live)
    a2 = assess(_finding(kb), _evidence(), kb, ReplayProvider(rec))
    assert a1["verdict"] == a2["verdict"] == "unresolved"
    # a changed request has no recording: operational error, not a verdict
    e = _evidence()
    e["items"][0]["text"] += "\n    7  pass"
    a3 = assess(_finding(kb), e, kb, ReplayProvider(rec))
    assert a3["status"] == "error" and a3["error"]["kind"] == "no-recorded-response"


def test_conventional_prompt_normalisation(kb):
    f, e = _finding(kb), _evidence()
    ok = assess(f, e, kb, ScriptedProvider(lambda r: json.dumps(
        {"verdict": "not_vulnerable", "evidence": ["ev-1"],
         "quote": 'uid = int(request.args.get("id"))', "confidence": "high",
         "rationale": "int"})), prompt="conventional.v1")
    assert ok["verdict"] == "not_vulnerable"
    bad = assess(f, e, kb, ScriptedProvider(lambda r: json.dumps(
        {"verdict": "not_vulnerable", "evidence": ["ev-1"],
         "quote": "# the id is validated by the gateway", "confidence": "high",
         "rationale": "comment"})), prompt="conventional.v1")
    assert bad["verdict"] == "unresolved"


def test_missing_sdk_is_a_configuration_error(monkeypatch):
    import builtins
    real = builtins.__import__

    def fake(name, *a, **k):
        if name == "anthropic":
            raise ImportError("no")
        return real(name, *a, **k)
    monkeypatch.setattr(builtins, "__import__", fake)
    from vygl_rules.providers import make_provider
    with pytest.raises(ProviderError) as ei:
        make_provider("anthropic", "claude-opus-5")
    assert ei.value.kind == "configuration"


def test_unreachable_endpoint_is_provider_unavailable(kb):
    from vygl_rules.providers import make_provider
    p = make_provider("openai-compatible", "local-model", base_url="http://127.0.0.1:9",
                      timeout=2)
    assert p.remote is False
    a = assess(_finding(kb), _evidence(), kb, p)
    assert a["status"] == "error" and a["error"]["kind"] == "provider-unavailable"


def test_no_provider_by_default():
    from vygl_rules.providers import make_provider
    assert make_provider(None) is None and make_provider("none") is None


def test_rule_without_spec_uses_class_knowledge_by_cwe(kb):
    f = _finding(kb)
    f["rule"]["id"] = "vygl.python.sql.dbapi-execute-injection-audit"   # no spec
    f["rule"]["spec"] = None
    f["rule"]["cwe"] = ["CWE-89: SQL Injection"]
    f["conditions"] = []
    from vygl_rules.assess import base_conditions, render_prompt
    base = base_conditions(f, _evidence(), kb)
    assert {c["ref"] for c in base} == {"sql-injection#" + x for x in (
        "attacker-control", "enters-sql-text", "no-effective-neutralization", "executed-as-sql")}
    assert all(c["status"] == "unresolved" for c in base)
    req = render_prompt("structured.v1", f, _evidence(), kb, base)
    assert "no specification" in req.user and "sql-injection#parameterized-query" in req.user
    out = normalize({"conditions": [], "verdict": "not_vulnerable", "missing_context": [],
                     "confidence": "high", "rationale": "",
                     "mitigations": [{"ref": C + "numeric-coercion", "effective": "yes",
                                      "evidence": ["ev-1"],
                                      "quote": 'uid = int(request.args.get("id"))',
                                      "rationale": ""}]},
                    "structured.v1", f, _evidence(), kb, base)
    assert out["verdict"] == "not_vulnerable"
    ident = identity(f, _evidence(), kb, None, None)
    assert ident["spec_sha256"] is None and ident["knowledge_sha256"] == kb.class_sha256(
        "sql-injection")
