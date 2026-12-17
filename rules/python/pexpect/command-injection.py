import os
import shlex
import sys

import pexpect
from flask import Flask, request

app = Flask(__name__)


@app.route("/spawn")
def spawn_cmd():
    host = request.args.get("host")
    # ruleid: vygl.python.pexpect.command-injection
    pexpect.spawn("ping -c 1 " + host)
    return "ok"


@app.route("/run")
def run_cmd():
    target = request.form.get("target")
    # ruleid: vygl.python.pexpect.command-injection
    return pexpect.run("nslookup " + target)


@app.route("/runu")
def runu_cmd():
    arg = request.args["arg"]
    # ruleid: vygl.python.pexpect.command-injection
    return pexpect.runu("ls " + arg)


@app.route("/spawnu")
def spawnu_cmd():
    cmd = request.args.get("cmd")
    # ruleid: vygl.python.pexpect.command-injection
    pexpect.spawnu(cmd)
    return "ok"


def env_spawn():
    prog = os.environ.get("HELPER")
    # ruleid: vygl.python.pexpect.command-injection
    pexpect.spawn(prog)


@app.route("/safe")
def safe_spawn():
    host = request.args.get("host")
    # ok: vygl.python.pexpect.command-injection
    pexpect.spawn("ping", args=["-c", "1", shlex.quote(host)])
    return "ok"
