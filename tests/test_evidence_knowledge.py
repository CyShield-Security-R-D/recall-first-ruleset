"""Evidence collection stays inside its scope; knowledge references must resolve."""
import os
import shutil

import pytest
import yaml

from conftest import REPO
from vygl_rules.evidence import Budget, collect, js_enclosing, python_enclosing
from vygl_rules.knowledge import KnowledgeBase


def _finding(path, line, lang="python", bindings=None):
    return {"id": "f-0000000000000001", "rule": {"id": "x"},
            "source": {"path": path, "sha256": "0", "language": lang},
            "location": {"path": path, "start": line, "end": line}, "bindings": bindings or {},
            "flow": None}


def test_python_enclosing_and_decorators():
    lines = ["@app.route('/x')", "@login_required", "def view():", "    a = 1",
             "    return a", "", "def other():", "    pass"]
    start, end, name, decos, defline = python_enclosing(lines, 4)
    assert (start, end, name, decos, defline) == (1, 5, "view", [1, 2], 3)
    assert python_enclosing(lines, 8)[2] == "other"


def test_js_enclosing_ignores_braces_in_strings():
    lines = ["router.get('/x', async (req, res) => {", "  const s = '}}}';",
             "  db.query(s);", "});"]
    assert js_enclosing(lines, 3)[:2] == (1, 4)


def test_route_registration_ignores_names_inside_path_strings(tmp_path):
    (tmp_path / "app.py").write_text(
        "from flask import request\n"
        "@app.route('/legacy/lookup')\n"
        "def legacy():\n    pass\n\n"
        "def lookup():\n    x = request.args['a']\n    return x\n")
    spec = {"context": [{"id": "routing", "retrieve": [{"kind": "route-registration"}],
                         "checks": []}]}
    b = collect(_finding("app.py", 7), spec, str(tmp_path))
    req = b["requests"][0]
    assert req["status"] == "not-found", "a path string containing the name is not a registration"
    (tmp_path / "app.py").write_text((tmp_path / "app.py").read_text() +
                                     "app.add_url_rule('/lookup', view_func=lookup)\n")
    b = collect(_finding("app.py", 7), spec, str(tmp_path))
    assert b["requests"][0]["status"] == "found"


def test_reads_never_leave_the_root(tmp_path):
    secret = tmp_path / "secret.py"
    secret.write_text("TOKEN = 'x'\n")
    repo = tmp_path / "repo"
    repo.mkdir()
    (repo / "app.py").write_text("def f():\n    return 1\n")
    os.symlink(secret, repo / "link.py")
    spec = {"context": [{"id": "defs", "retrieve": [{"kind": "definition",
                                                      "binding": "$F"}], "checks": []}]}
    b = collect(_finding("app.py", 2, bindings={"$F": {"text": "TOKEN", "start": 1, "end": 1}}),
                spec, str(repo))
    assert all(it["path"] != "link.py" for it in b["items"])
    assert all(os.path.realpath(os.path.join(repo, it["path"])).startswith(str(repo))
               for it in b["items"])


def test_budget_exhaustion_is_recorded_not_hidden(tmp_path):
    (tmp_path / "app.py").write_text("def f():\n    return g()\n")
    for i in range(5):
        (tmp_path / f"m{i}.py").write_text("def g():\n    pass\n")
    spec = {"context": [{"id": "callee", "retrieve": [{"kind": "definition",
                                                        "binding": "$G"}], "checks": []}]}
    b = collect(_finding("app.py", 2, bindings={"$G": {"text": "g", "start": 2, "end": 2}}),
                spec, str(tmp_path), budget=Budget(max_files=2))
    assert b["requests"][0]["status"] == "truncated"


def test_comment_only_lines_never_satisfy_a_check(tmp_path):
    (tmp_path / "app.py").write_text("from flask import request\n"
                                     "# @app.route('/x')  (disabled)\n"
                                     "def view():\n    return request.args['a']\n")
    spec = {"context": [{"id": "routing", "retrieve": [{"kind": "window", "lines": 3}],
                         "checks": [{"id": "deco", "kind": "regex-present",
                                     "pattern": r"@\s*[\w.]+\.route\(",
                                     "effect": {"condition": "c#x", "status": "established"}}]}]}
    b = collect(_finding("app.py", 4), spec, str(tmp_path))
    assert b["checks"] == []


# ------------------------------------------------------------------- knowledge

@pytest.fixture
def kb_copy(tmp_path):
    for d in ("knowledge", "rules/python/flask", "examples/repairs"):
        src = os.path.join(REPO, d)
        dst = tmp_path / d
        shutil.copytree(src, dst)
    return tmp_path


def test_repository_knowledge_has_no_dangling_references():
    kb = KnowledgeBase.load(REPO)
    errors = [i for i in kb.validate() if i.level == "error"]
    assert errors == [], [str(e) for e in errors]


@pytest.mark.parametrize("mutate,expect", [
    (lambda d: d["conditions"][0].__setitem__("ref", "sql-injection#no-such-condition"),
     "dangling condition ref"),
    (lambda d: d["mitigations"][0].__setitem__("ref", "ssrf#host-allowlist"),
     "dangling mitigation ref"),
    (lambda d: d["context"][0]["checks"][0]["effect"].__setitem__("condition",
                                                                  "sql-injection#nope"),
     "unknown condition"),
    (lambda d: d["conditions"].pop(), "class conditions not covered"),
    (lambda d: d.__setitem__("rule", "rules/python/flask/missing.yaml"), "missing"),
    (lambda d: d["tests"].__setitem__("semantic", ["knowledge/tests/nope.py"]), "missing"),
])
def test_dangling_references_are_rejected(kb_copy, mutate, expect):
    p = kb_copy / "knowledge/specs/python/flask/sql-injection.yaml"
    doc = yaml.safe_load(p.read_text())
    mutate(doc)
    p.write_text(yaml.safe_dump(doc, sort_keys=False))
    msgs = [str(i) for i in KnowledgeBase.load(str(kb_copy)).validate() if i.level == "error"]
    assert any(expect in m for m in msgs), msgs
