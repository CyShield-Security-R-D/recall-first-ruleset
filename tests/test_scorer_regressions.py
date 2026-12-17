"""M0: the demonstrated failures of the v1 CVE scorer, reproduced, and v2's behaviour.

Each ``test_v1_*`` pins a defect of the frozen historical scorer
(benchmark/score_cve_v1.py) so the evidence ledger's claims about it stay
checkable; each ``test_v2_*`` shows the corrected behaviour on the same input.
"""
import importlib.util
import json
import os

import pytest

from conftest import REPO
from vygl_rules import engine as E
from vygl_rules.eval import acquisition, cve


def _load_v1():
    spec = importlib.util.spec_from_file_location(
        "score_cve_v1", os.path.join(REPO, "benchmark", "score_cve_v1.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(text)
    return path


VULN = "\n".join(["def handler(req):", "    q = req.args['id']", "    SINK(q)", "    return 1",
                  ""] + [f"# filler {i}" for i in range(40)] + ["SINK(other_query)", ""])
FIXED = "\n".join(["def handler(req):", "    q = int(req.args['id'])",
                   "    safe_call(q)", "    return 1", ""] + [f"# filler {i}" for i in range(40)]
                  + ["SINK(other_query)", ""])


def _corpus(tmp_path, cid="CVE-0000-0001", fix_text=FIXED, fix_present=True):
    root = tmp_path / "cve"
    _write(str(root / cid / "vuln" / "app.py"), VULN)
    if fix_present:
        _write(str(root / cid / "fix" / "app.py"), fix_text)
    entry = {"id": cid, "cwe": 89, "class": "sql-injection", "sast_detectable": True,
             "vuln_commit": "a" * 40, "fix_commit": "b" * 40, "repo": "r",
             "files": [{"path": "app.py", "lines": [3]}], "_corpus": "cve-python"}
    return str(root), entry


def _v2(tmp_path, fake_engine, entry, cve_root, rules_root):
    eng = E.identify_engine(fake_engine)
    side = cve.Side("t", eng, rules_root, E.ScanOptions())
    recs = cve.scan_corpus([entry], side, cve_root, E.ScanCache(None))
    case = cve.collect_evidence([entry], recs, cve_root)[0]
    return case, cve.decide(case, cve.ScoreConfig())


def _record(cve_root, cid, tree, paths_state):
    rec = {"schema": acquisition.RECORD_SCHEMA, "entry": cid, "tree": tree,
           "requested_commit": "x", "head_commit": "x", "paths": paths_state, "errors": []}
    acquisition.write_record(os.path.join(cve_root, cid, tree), rec)


def _verified(cve_root, cid):
    from vygl_rules.hashing import git_blob_id
    for tree in ("vuln", "fix"):
        p = os.path.join(cve_root, cid, tree, "app.py")
        if os.path.exists(p):
            _record(cve_root, cid, tree, {"app.py": {"state": "present",
                                                     "blob": git_blob_id(open(p, "rb").read())}})


@pytest.fixture
def rules_root(py_config):
    return os.path.dirname(py_config)


# ---------------------------------------------------- 1. failed scans cached empty

def test_v1_caches_a_failed_scan_as_an_empty_result(fake_engine, rules_root, tmp_path,
                                                    monkeypatch):
    v1 = _load_v1()
    monkeypatch.setattr(v1, "CACHE_DIR", str(tmp_path / "v1cache"))
    monkeypatch.setenv("FAKE_ENGINE_MODE", "invalid_config")
    t = _write(str(tmp_path / "t" / "a.py"), "SINK(x)\n")
    v1.scan_batch(fake_engine, rules_root, "fp", "python", [t], 60)
    cached = json.load(open(v1._cache_path("fp", fake_engine, t)))
    assert cached == []          # the failure is now a permanent "no findings"
    monkeypatch.setenv("FAKE_ENGINE_MODE", "normal")
    assert v1.scan_file(fake_engine, rules_root, "fp", "python", t, {}, 60) == []


def test_v1_caches_a_rule_timeout_as_clean(fake_engine, rules_root, tmp_path, monkeypatch):
    v1 = _load_v1()
    monkeypatch.setattr(v1, "CACHE_DIR", str(tmp_path / "v1cache"))
    t = _write(str(tmp_path / "t" / "slow.py"), "SINK(x)\n")
    v1.scan_batch(fake_engine, rules_root, "fp", "python", [t], 60)
    assert json.load(open(v1._cache_path("fp", fake_engine, t))) == []


def test_v2_failed_scan_is_unresolved_not_a_miss(fake_engine, rules_root, tmp_path,
                                                 monkeypatch):
    cve_root, entry = _corpus(tmp_path)
    _verified(cve_root, entry["id"])
    monkeypatch.setenv("FAKE_ENGINE_MODE", "invalid_config")
    case, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert out["detection"] == "unresolved"
    assert cve.incomplete_required([case])


# ------------------------------------------ 2. missing patched file receives credit

def test_v1_credits_a_missing_fixed_file(fake_engine, rules_root, tmp_path, monkeypatch):
    v1 = _load_v1()
    cve_root, entry = _corpus(tmp_path, fix_present=False)
    monkeypatch.setattr(v1, "CVE_ROOT", cve_root)
    monkeypatch.setattr(v1, "CACHE_DIR", str(tmp_path / "v1cache"))
    s = v1.score([entry], fake_engine, rules_root, 3, False, 60, False)
    assert s["caught"] == 1 and s["caught_by_rule"] == 1   # credit with no negative sample


def test_v2_missing_fixed_file_is_unresolved_unless_deletion_verified(fake_engine,
                                                                      rules_root, tmp_path):
    cve_root, entry = _corpus(tmp_path, fix_present=False)
    _verified(cve_root, entry["id"])
    _, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert out["detection"] == "detected"
    assert out["discrimination"] == "unresolved"            # no record for the fix tree
    _record(cve_root, entry["id"], "fix", {"app.py": {"state": "absent",
                                                      "reason": "absent-at-commit"}})
    _, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert out["discrimination"] == "unresolved"            # rename not excluded
    _record(cve_root, entry["id"], "fix", {"app.py": {"state": "absent", "reason": "deleted"}})
    _, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert out["discrimination"] == "site_removed"          # counted, but not as discrimination
    summ = cve.summarize([], [out])
    assert summ["rates"]["discrimination_recall"] == 0.0
    assert summ["rates"]["legacy_comparable_caught"] == 1.0


# ------------------------------- 3. an unrelated same-rule warning cancels a catch

def test_v1_unrelated_same_rule_warning_cancels_detection(fake_engine, rules_root, tmp_path,
                                                          monkeypatch):
    v1 = _load_v1()
    cve_root, entry = _corpus(tmp_path)
    monkeypatch.setattr(v1, "CVE_ROOT", cve_root)
    monkeypatch.setattr(v1, "CACHE_DIR", str(tmp_path / "v1cache"))
    s = v1.score([entry], fake_engine, rules_root, 3, False, 60, False)
    assert s["flagged_vuln"] == 1
    assert s["caught_by_rule"] == 0 and s["caught"] == 0    # cancelled by line ~46


def test_v2_distinct_warning_elsewhere_does_not_cancel(fake_engine, rules_root, tmp_path):
    cve_root, entry = _corpus(tmp_path)
    _verified(cve_root, entry["id"])
    _, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert out["detection"] == "detected"
    assert out["discrimination"] == "discriminated"
    assert out["fix_same_rule_elsewhere"] == 1               # reported, unadjudicated
    assert out["site_negative"] == "clean"


def test_v2_warning_at_the_fixed_site_persists(fake_engine, rules_root, tmp_path):
    still = FIXED.replace("safe_call(q)", "SINK(q)  # ineffective fix")
    cve_root, entry = _corpus(tmp_path, fix_text=still)
    _verified(cve_root, entry["id"])
    _, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert out["discrimination"] == "persisted" and out["site_negative"] == "flagged"


# ---------------------------------------------------------- 4. ambiguous evidence

def _case(lines=(10,), vfind=(), ffind=(), vstatus="ok", fstatus="ok",
          image=None, similarity=0.9, vacq="verified-present", facq="verified-present"):
    image = image or {"start": 10, "end": 10, "kind": "modified", "size": 1, "opcodes": []}
    return {"id": "C", "cwe": 89, "class": "sql-injection", "eligible": True, "eco": "python",
            "sites": [{"path": "a.py", "fix_path": "a.py", "lines": list(lines),
                       "lang": "python",
                       "vuln": {"acquisition": vacq, "scan": {"status": vstatus,
                                                              "diagnostics": []},
                                "findings": list(vfind)},
                       "fix": {"acquisition": facq, "scan": {"status": fstatus,
                                                             "diagnostics": []},
                               "findings": list(ffind), "image": image,
                               "similarity": similarity}}]}


def F(rule="r.sqli", line=10, cwes=(89,), end=None):
    return {"rule": rule, "start": line, "end": end or line, "cwes": list(cwes),
            "security": True}


def test_parent_cwe_at_site_is_unresolved_not_a_miss():
    out = cve.decide(_case(vfind=[F(cwes=(74,))]), cve.ScoreConfig())
    assert out["detection"] == "unresolved"


def test_partial_scan_without_detection_is_unresolved_but_detection_stands():
    assert cve.decide(_case(vstatus="partial"), cve.ScoreConfig())["detection"] == "unresolved"
    out = cve.decide(_case(vstatus="partial", vfind=[F()]), cve.ScoreConfig())
    assert out["detection"] == "detected"


def test_unsupported_language_is_a_miss_in_coverage_accounting():
    out = cve.decide(_case(vstatus="unsupported"), cve.ScoreConfig())
    assert out["detection"] == "not_detected" and "unsupported" in out["detection_reasons"][0]


def test_same_rule_inside_a_huge_rewritten_hunk_is_unresolved():
    big = {"start": 5, "end": 120, "kind": "modified", "size": 116, "opcodes": []}
    out = cve.decide(_case(vfind=[F()], ffind=[F(line=80)], image=big), cve.ScoreConfig())
    assert out["discrimination"] == "unresolved"


def test_fixed_side_partial_scan_cannot_earn_discrimination():
    out = cve.decide(_case(vfind=[F()], fstatus="partial"), cve.ScoreConfig())
    assert out["discrimination"] == "unresolved"


def test_multi_file_case_counts_once_and_duplicates_once():
    c = _case(vfind=[F(), F(line=11), F(rule="r.other")])
    second = json.loads(json.dumps(c["sites"][0]))
    second["path"] = "b.py"
    second["vuln"]["findings"] = []
    c["sites"].append(second)
    out = cve.decide(c, cve.ScoreConfig())
    assert out["detection"] == "detected"
    assert out["detected_by"] == ["r.other", "r.sqli"]
    summ = cve.summarize([c], [out])
    assert summ["counts"]["eligible"] == 1 and summ["detection"] == {"detected": 1}


def test_unresolved_cases_stay_in_the_denominator():
    outs = [cve.decide(_case(vfind=[F()]), cve.ScoreConfig()),
            cve.decide(_case(vstatus="failed"), cve.ScoreConfig())]
    summ = cve.summarize([], outs)
    assert summ["counts"]["eligible"] == 2
    assert summ["rates"]["detection_recall"] == 0.5
    assert len(cve.unresolved_listing(outs)) == 1


def test_long_findings_localise_by_start_line():
    # a 60-line region match that happens to cover the annotated line is not a detection
    out = cve.decide(_case(vfind=[F(line=1, end=60)]), cve.ScoreConfig())
    assert out["detection"] == "not_detected"


def test_unmapped_extension_is_unsupported_not_missing(tmp_path, fake_engine, rules_root):
    cve_root, entry = _corpus(tmp_path)
    entry["files"] = [{"path": "Views/Edit.cshtml", "lines": [3]}]
    _write(os.path.join(cve_root, entry["id"], "vuln", "Views", "Edit.cshtml"), VULN)
    _write(os.path.join(cve_root, entry["id"], "fix", "Views", "Edit.cshtml"), FIXED)
    case, out = _v2(tmp_path, fake_engine, entry, cve_root, rules_root)
    assert case["sites"][0]["vuln"]["scan"]["status"] == E.UNSUPPORTED
    assert out["detection"] == "not_detected"   # a coverage gap is a miss, not "unresolved"


def test_unrelated_cwe_at_site_is_a_miss_not_unresolved():
    # CWE-1321 (prototype pollution) is not a parent of an SQL-injection defect
    out = cve.decide(_case(vfind=[F(cwes=(1321,))]), cve.ScoreConfig())
    assert out["detection"] == "not_detected"
