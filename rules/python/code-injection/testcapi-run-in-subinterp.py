import os

import _testcapi
import _testinternalcapi
from test import support
from test.support import run_in_subinterp


def execute_job_body(job):
    # ruleid: vygl.python.code-injection.testcapi-run-in-subinterp
    return _testcapi.run_in_subinterp(job["body"])


def execute_env_hook():
    hook_source = os.environ.get("STARTUP_HOOK", "")
    # ruleid: vygl.python.code-injection.testcapi-run-in-subinterp
    _testinternalcapi.run_in_subinterp(hook_source)


def execute_templated(module_name):
    # ruleid: vygl.python.code-injection.testcapi-run-in-subinterp
    support.run_in_subinterp("import %s" % module_name)


def execute_from_file(script_path):
    with open(script_path) as fh:
        # ruleid: vygl.python.code-injection.testcapi-run-in-subinterp
        return run_in_subinterp(fh.read())


def smoke_check():
    # ok: vygl.python.code-injection.testcapi-run-in-subinterp
    status = _testcapi.run_in_subinterp("import zlib; zlib.crc32(b'x')")
    # ok: vygl.python.code-injection.testcapi-run-in-subinterp
    run_in_subinterp("assert 1 + 1 == 2")
    return status
