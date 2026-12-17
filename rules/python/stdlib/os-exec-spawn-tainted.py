import os
import pty
import shlex
import sys

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/exec")
def run_exec():
    prog = request.args.get("prog")
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    os.execvp(prog, [prog])


@app.route("/spawn")
def run_spawn():
    binary = request.form.get("binary")
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    os.spawnv(os.P_WAIT, binary, [binary])


def argv_exec():
    target = sys.argv[1]
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    os.execl(target, target)


def env_posix_spawn():
    prog = os.environ.get("HELPER")
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    os.posix_spawn(prog, [prog], os.environ)


def django_pty(request):
    cmd = request.GET.get("cmd")
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    pty.spawn(cmd)


@app.route("/startfile")
def run_startfile():
    path = request.args.get("path")
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    os.startfile(path)


@app.route("/spawnlpe")
def run_spawnlpe():
    prog = request.args.get("prog")
    # ruleid: vygl.python.stdlib.os-exec-spawn-tainted
    os.spawnlpe(os.P_WAIT, prog, prog, os.environ)


@app.route("/safe")
def safe_exec():
    name = request.args.get("name")
    safe = shlex.quote(name)
    # ok: vygl.python.stdlib.os-exec-spawn-tainted
    os.execv("/usr/bin/echo", ["echo", safe])
