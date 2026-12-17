import os
import subprocess

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/run")
def run_cmd():
    cmd = request.args.get("cmd")
    # ruleid: vygl.python.injection.os-command-injection
    os.system(cmd)


@app.route("/run-popen")
def run_popen():
    target = request.form.get("host")
    # ruleid: vygl.python.injection.os-command-injection
    os.popen("ping " + target)


@app.route("/run-shell")
def run_shell():
    cmd = request.args.get("cmd")
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.Popen(cmd, shell=True)


@app.route("/getoutput")
def getoutput_sink():
    arg = request.args.get("arg")
    # ruleid: vygl.python.injection.os-command-injection
    return subprocess.getoutput("ls " + arg)


@app.route("/exec")
def exec_sink():
    prog = request.args.get("prog")
    # ruleid: vygl.python.injection.os-command-injection
    os.execvp(prog, [prog])


@app.route("/spawn")
def spawn_sink():
    prog = request.args.get("prog")
    # ruleid: vygl.python.injection.os-command-injection
    os.spawnv(os.P_WAIT, prog, [prog])


@app.route("/env")
def env_sink():
    target = os.environ.get("TARGET")
    # ruleid: vygl.python.injection.os-command-injection
    os.system("ping " + target)


@app.route("/safe-constant")
def safe_constant():
    # ok: vygl.python.injection.os-command-injection
    os.system("ls -la")
