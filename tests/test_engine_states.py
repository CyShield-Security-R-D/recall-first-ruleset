"""M0: every scan target ends in an explicit state; only complete scans are negatives."""
import os
import shutil

import pytest

from vygl_rules import engine as E
from conftest import invocations, real_engine


def _scan(fake_engine, cfg_dir, targets, cache=None, **kw):
    eng = E.identify_engine(fake_engine)
    cfg = E.ConfigSet.from_paths([cfg_dir])
    return E.scan(eng, cfg, targets, E.ScanOptions(), cache or E.ScanCache(None), **kw)


def _w(tmp_path, name, text):
    p = tmp_path / name
    p.write_text(text)
    return str(p)


def test_ok_and_findings(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "a.py", "x = 1\nSINK(x)\n")
    r = _scan(fake_engine, py_config, [t])[t]
    assert r["status"] == E.OK and len(r["findings"]) == 1 and r["cacheable"]


def test_clean_file_is_ok_with_no_findings(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "clean.py", "x = 1\n")
    r = _scan(fake_engine, py_config, [t])[t]
    assert r["status"] == E.OK and r["findings"] == []


@pytest.mark.parametrize("mode,kind", [("crash", "invalid-output"),
                                       ("garbage", "invalid-output"),
                                       ("invalid_config", "engine-error")])
def test_invocation_failures_are_failed_not_negative(fake_engine, py_config, tmp_path,
                                                     monkeypatch, mode, kind):
    monkeypatch.setenv("FAKE_ENGINE_MODE", mode)
    t = _w(tmp_path, "a.py", "SINK(x)\n")
    cache = E.ScanCache(str(tmp_path / "cache"))
    r = _scan(fake_engine, py_config, [t], cache)[t]
    assert r["status"] == E.FAILED
    assert r["diagnostics"][0]["kind"] == kind
    assert not r["cacheable"]
    assert not (tmp_path / "cache").exists(), "a failed scan must never be cached"


def test_rule_timeout_is_partial_and_not_cached(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "slow.py", "SINK(x)\n")
    cache = E.ScanCache(str(tmp_path / "cache"))
    r = _scan(fake_engine, py_config, [t], cache)[t]
    assert r["status"] == E.PARTIAL
    assert r["diagnostics"][0]["kind"] == "resource-limit"
    assert not r["cacheable"]


def test_partial_parse_is_partial_but_deterministic(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "partial.py", "SINK(x)\n")
    r = _scan(fake_engine, py_config, [t])[t]
    assert r["status"] == E.PARTIAL and r["cacheable"] and len(r["findings"]) == 1


def test_silently_unscanned_target_is_failed(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "skip_me.py", "SINK(x)\n")
    r = _scan(fake_engine, py_config, [t])[t]
    assert r["status"] == E.FAILED
    assert r["diagnostics"][-1]["kind"] == "not-scanned"


def test_unsupported_language_is_explicit(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "a.js", "SINK(x)\n")
    r = _scan(fake_engine, py_config, [t])[t]
    assert r["status"] == E.UNSUPPORTED and r["diagnostics"][0]["kind"] == "no-rules"


def test_missing_target_is_missing_and_does_not_void_the_batch(fake_engine, py_config,
                                                               tmp_path):
    good = _w(tmp_path, "a.py", "SINK(x)\n")
    gone = str(tmp_path / "gone.py")
    recs = _scan(fake_engine, py_config, [good, gone])
    assert recs[gone]["status"] == E.MISSING
    assert recs[good]["status"] == E.OK and len(recs[good]["findings"]) == 1


def test_one_bad_target_is_isolated_by_retry(fake_engine, py_config, tmp_path, monkeypatch):
    # A target that disappears between the existence check and the engine run makes
    # the fake (like semgrep) abort the whole invocation; the retry pins the failure.
    good = _w(tmp_path, "a.py", "SINK(x)\n")
    racy = _w(tmp_path, "racy.py", "SINK(x)\n")
    real_invoke = E._invoke

    def invoke(engine, config, options, targets, timeout):
        if os.path.exists(racy) and len(targets) > 1:
            os.remove(racy)
        return real_invoke(engine, config, options, targets, timeout)

    monkeypatch.setattr(E, "_invoke", invoke)
    recs = _scan(fake_engine, py_config, [good, racy])
    assert recs[good]["status"] == E.OK
    assert recs[racy]["status"] == E.FAILED


def test_process_timeout_is_failed(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "hang.py", "SINK(x)\n")
    r = _scan(fake_engine, py_config, [t], timeout=2)[t]
    assert r["status"] == E.FAILED and r["diagnostics"][0]["kind"] == "process-timeout"


def test_unloadable_rule_is_a_config_diagnostic_not_a_target_failure(fake_engine, py_config,
                                                                    tmp_path, monkeypatch):
    monkeypatch.setenv("FAKE_ENGINE_MODE", "rule_parse_error")
    t = _w(tmp_path, "a.py", "SINK(x)\n")
    r = _scan(fake_engine, py_config, [t])[t]
    assert r["status"] == E.OK and len(r["findings"]) == 1
    assert r["config_diagnostics"][0]["kind"] == "rules-unloadable"
    assert r["config_diagnostics"][0]["rule_ids"] == ["fake.broken"]


# ---------------------------------------------------------------- cache identity

def test_cache_hit_requires_identical_content(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "a.py", "SINK(x)\n")
    cache = E.ScanCache(str(tmp_path / "cache"))
    _scan(fake_engine, py_config, [t], cache)
    assert invocations(tmp_path) == 1
    r = _scan(fake_engine, py_config, [t], cache)[t]
    assert r.get("cache_hit") and invocations(tmp_path) == 1
    # same path, new bytes -> rescan
    open(t, "w").write("x = 1\n")
    r = _scan(fake_engine, py_config, [t], cache)[t]
    assert not r.get("cache_hit") and r["findings"] == [] and invocations(tmp_path) == 2


def test_cache_invalidated_by_rule_content_not_mtime(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "a.py", "SINK(x)\n")
    cache = E.ScanCache(str(tmp_path / "cache"))
    _scan(fake_engine, py_config, [t], cache)
    rule = os.path.join(py_config, "fake.yaml")
    st = os.stat(rule)
    # touching the rule (new mtime, same bytes) must still hit
    os.utime(rule, (st.st_atime + 100, st.st_mtime + 100))
    assert _scan(fake_engine, py_config, [t], cache)[t].get("cache_hit")
    # changing bytes and restoring the old mtime must miss (v1 would have hit)
    text = open(rule).read().replace("message: m", "message: changed")
    open(rule, "w").write(text)
    os.utime(rule, (st.st_atime, st.st_mtime))
    assert not _scan(fake_engine, py_config, [t], cache)[t].get("cache_hit")


def test_cache_invalidated_by_options_and_engine(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "a.py", "SINK(x)\n")
    cache = E.ScanCache(str(tmp_path / "cache"))
    eng = E.identify_engine(fake_engine)
    cfg = E.ConfigSet.from_paths([py_config])
    E.scan(eng, cfg, [t], E.ScanOptions(rule_timeout=30), cache)
    assert not E.scan(eng, cfg, [t], E.ScanOptions(rule_timeout=5), cache)[t].get("cache_hit")
    other = E.EngineIdentity(name=eng.name, path=eng.path, version="9.9.9", sha256=eng.sha256)
    assert not E.scan(other, cfg, [t], E.ScanOptions(rule_timeout=30), cache)[t].get(
        "cache_hit")
    # jobs is not result-relevant: still a hit
    assert E.scan(eng, cfg, [t], E.ScanOptions(rule_timeout=30, jobs=2), cache)[t].get(
        "cache_hit")


def test_corrupt_cache_record_is_ignored(fake_engine, py_config, tmp_path):
    t = _w(tmp_path, "a.py", "SINK(x)\n")
    cache = E.ScanCache(str(tmp_path / "cache"))
    rec = _scan(fake_engine, py_config, [t], cache)[t]
    path = cache._path(rec["key"])
    open(path, "w").write("{not json")
    r = _scan(fake_engine, py_config, [t], cache)[t]
    assert not r.get("cache_hit") and r["status"] == E.OK


# ------------------------------------------------------------ real engines, if any

@pytest.mark.engine
@pytest.mark.parametrize("name", ["opengrep", "semgrep"])
def test_real_engine_states(name, tmp_path, py_config):
    if not real_engine(name):
        pytest.skip(f"{name} not on PATH")
    rule = os.path.join(py_config, "fake.yaml")
    open(rule, "w").write("""rules:
- id: t.sys
  languages: [python]
  severity: ERROR
  message: m
  pattern: os.system(...)
""")
    good = _w(tmp_path, "good.py", "import os\nos.system(input())\n")
    bad = _w(tmp_path, "bad.py", "import os\ndef f(:\n    os.system(x\n")
    other = _w(tmp_path, "other.js", "x = 1\n")
    eng = E.identify_engine(name)
    recs = E.scan(eng, E.ConfigSet.from_paths([py_config]), [good, bad, other],
                  E.ScanOptions())
    assert recs[good]["status"] == E.OK and len(recs[good]["findings"]) == 1
    assert recs[bad]["status"] == E.PARTIAL
    assert recs[other]["status"] == E.UNSUPPORTED
    badcfg = tmp_path / "badcfg"
    badcfg.mkdir()
    (badcfg / "r.yaml").write_text("rules:\n- id: x\n  pattern: [\n")
    r = E.scan(eng, E.ConfigSet.from_paths([str(badcfg)]), [good], E.ScanOptions())[good]
    assert r["status"] == E.FAILED


def test_javascript_rules_also_cover_typescript_files(tmp_path):
    """Engines apply `javascript` rules to .ts files (not `typescript` rules to .js);
    target selection and the no-rules state must agree, or a JavaScript-only rule
    scanned alone silently skips TypeScript files it reports on in production."""
    from vygl_rules import engine as E
    js = tmp_path / "js.yaml"
    js.write_text("rules:\n- id: x\n  languages: [javascript]\n  severity: ERROR\n"
                  "  message: m\n  pattern: f()\n")
    ts = tmp_path / "ts.yaml"
    ts.write_text("rules:\n- id: y\n  languages: [typescript]\n  severity: ERROR\n"
                  "  message: m\n  pattern: f()\n")
    cjs, cts = E.ConfigSet.from_paths([str(js)]), E.ConfigSet.from_paths([str(ts)])
    assert cjs.applies_to("typescript") and cjs.applies_to("javascript")
    assert cts.applies_to("typescript") and not cts.applies_to("javascript")
    assert E.covered_languages({"javascript"}) == {"javascript", "typescript"}
