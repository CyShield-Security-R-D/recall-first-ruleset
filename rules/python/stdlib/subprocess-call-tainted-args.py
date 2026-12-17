import os
import shlex
import subprocess
import sys

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/run")
def run_prog():
    prog = request.args.get("prog")
    # ruleid: vygl.python.stdlib.subprocess-call-tainted-args
    subprocess.run([prog, "--version"])


@app.route("/popen")
def popen_prog():
    binary = request.form.get("binary")
    # ruleid: vygl.python.stdlib.subprocess-call-tainted-args
    subprocess.Popen([binary, "status"])


def argv_check_output():
    tool = sys.argv[1]
    # ruleid: vygl.python.stdlib.subprocess-call-tainted-args
    return subprocess.check_output([tool, "-l"])


def env_string_cmd():
    cmd = os.environ.get("CMD")
    # ruleid: vygl.python.stdlib.subprocess-call-tainted-args
    subprocess.run(cmd, shell=False)


@app.route("/safe")
def safe_run():
    arg = request.args.get("arg")
    safe = shlex.quote(arg)
    # ok: vygl.python.stdlib.subprocess-call-tainted-args
    subprocess.run(["/usr/bin/git", "log", safe])
