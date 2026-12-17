import os
import shlex
import sys

import paramiko
from flask import Flask, request

app = Flask(__name__)


@app.route("/run")
def run_via_client():
    host = request.args.get("host")
    ssh = paramiko.SSHClient()
    ssh.connect("box", username="root")
    # ruleid: vygl.python.paramiko.exec-command-injection-taint
    ssh.exec_command("ping " + host)


@app.route("/shell")
def run_via_invoke_shell():
    cmd = request.form.get("cmd")
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.exec-command-injection-taint
    ssh.invoke_shell(f"bash -c {cmd}")


def run_via_channel():
    name = os.environ.get("TARGET")
    transport = paramiko.Transport(("box", 22))
    chan = transport.open_session()
    # ruleid: vygl.python.paramiko.exec-command-injection-taint
    chan.exec_command("id " + name)


def run_via_argv():
    target = sys.argv[1]
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.exec-command-injection-taint
    ssh.exec_command("rm -rf {}".format(target))


@app.route("/safe")
def safe_quoted():
    host = request.args.get("host")
    ssh = paramiko.SSHClient()
    # ok: vygl.python.paramiko.exec-command-injection-taint
    ssh.exec_command("ping " + shlex.quote(host))


@app.route("/uptime")
def run_fixed_command_with_timeout():
    # The command is chosen by the application; the request value only sets
    # how long to wait for it.
    wait = request.args.get("wait")
    ssh = paramiko.SSHClient()
    ssh.connect("box", username="root")
    command = pick_health_command()
    # ok: vygl.python.paramiko.exec-command-injection-taint
    ssh.exec_command(command, timeout=wait)
