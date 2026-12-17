import os
import shlex
import sys

import invoke
from fabric import Connection
from flask import Flask, request

app = Flask(__name__)


@app.route("/deploy")
def remote_run():
    branch = request.args.get("branch")
    conn = Connection("web1.example.org")
    # ruleid: vygl.python.paramiko.fabric-run-injection-taint
    conn.run("git checkout " + branch)


@app.route("/restart")
def remote_sudo():
    svc = request.form.get("service")
    conn = Connection("web1.example.org")
    # ruleid: vygl.python.paramiko.fabric-run-injection-taint
    conn.sudo(f"systemctl restart {svc}")


def local_task():
    target = sys.argv[1]
    conn = Connection("web1.example.org")
    # ruleid: vygl.python.paramiko.fabric-run-injection-taint
    conn.local("tar czf backup.tgz {}".format(target))


def invoke_run_task():
    name = os.environ.get("ARTIFACT")
    # ruleid: vygl.python.paramiko.fabric-run-injection-taint
    invoke.run("rm -f " + name)


@app.route("/safe")
def safe_quoted():
    branch = request.args.get("branch")
    conn = Connection("web1.example.org")
    # ok: vygl.python.paramiko.fabric-run-injection-taint
    conn.run("git checkout " + shlex.quote(branch))


def safe_constant():
    conn = Connection("web1.example.org")
    # ok: vygl.python.paramiko.fabric-run-injection-taint
    conn.run("uptime")


@app.route("/status")
def remote_fixed_command_with_timeout():
    # The command is chosen by the application; the request value only sets
    # how long to wait for it.
    wait = request.args.get("wait")
    conn = Connection("web1.example.org")
    command = pick_health_command()
    # ok: vygl.python.paramiko.fabric-run-injection-taint
    conn.run(command, timeout=wait)
