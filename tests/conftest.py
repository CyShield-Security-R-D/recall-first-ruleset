import os
import shutil
import sys

import pytest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if REPO not in sys.path:
    sys.path.insert(0, REPO)

FAKE_ENGINE = os.path.join(REPO, "tests", "fake_engine", "opengrep")

PY_RULE = """rules:
- id: fake.sqli
  languages: [python]
  severity: ERROR
  message: m
  metadata: {cwe: ["CWE-89: SQL Injection"], category: security}
  pattern: SINK(...)
"""


@pytest.fixture
def fake_engine(tmp_path, monkeypatch):
    """Path to the fake engine; invocations are logged to tmp_path/engine.log."""
    log = tmp_path / "engine.log"
    monkeypatch.setenv("FAKE_ENGINE_LOG", str(log))
    monkeypatch.setenv("FAKE_ENGINE_MODE", "normal")
    from vygl_rules import engine as E
    E._ENGINE_CACHE.clear()
    return FAKE_ENGINE


@pytest.fixture
def py_config(tmp_path):
    d = tmp_path / "rules" / "python"
    d.mkdir(parents=True)
    (d / "fake.yaml").write_text(PY_RULE)
    return str(d)


def invocations(tmp_path) -> int:
    log = tmp_path / "engine.log"
    return len(log.read_text().splitlines()) if log.exists() else 0


def real_engine(name: str):
    return shutil.which(name)
