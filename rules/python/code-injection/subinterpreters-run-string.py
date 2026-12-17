import sys

import _interpreters
import _xxsubinterpreters
from test.support import interpreters


def run_tenant_snippet(snippet):
    sandbox = _xxsubinterpreters.create()
    # ruleid: vygl.python.code-injection.subinterpreters-run-string
    _xxsubinterpreters.run_string(sandbox, snippet)
    _xxsubinterpreters.destroy(sandbox)


def run_script_argument():
    ident = _interpreters.create()
    # ruleid: vygl.python.code-injection.subinterpreters-run-string
    _interpreters.run_string(ident, "print(" + sys.argv[1] + ")")


def run_with_high_level_api(formula):
    isolated = interpreters.create()
    # ruleid: vygl.python.code-injection.subinterpreters-run-string
    isolated.run_string(f"result = {formula}")


def warm_up_worker():
    ident = _interpreters.create()
    # ok: vygl.python.code-injection.subinterpreters-run-string
    _interpreters.run_string(ident, "import decimal, fractions")


def ping_worker():
    isolated = interpreters.create()
    # ok: vygl.python.code-injection.subinterpreters-run-string
    isolated.run_string("print('worker alive')")
    # ok: vygl.python.code-injection.subinterpreters-run-string
    isolated.close()
