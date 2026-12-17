import shlex

import paramiko
from flask import Flask, request

app = Flask(__name__)


@app.route("/proxy")
def proxy_via_arg():
    jump = request.args.get("jump")
    # ruleid: vygl.python.paramiko.proxycommand-injection-taint
    sock = paramiko.ProxyCommand(f"ssh -W %h:%p {jump}")
    return sock


@app.route("/proxy2")
def proxy_concat():
    host = request.form.get("bastion")
    # ruleid: vygl.python.paramiko.proxycommand-injection-taint
    sock = paramiko.ProxyCommand("nc -X connect -x " + host + " %h %p")
    return sock


@app.route("/proxy-safe")
def proxy_quoted():
    jump = request.args.get("jump")
    # ok: vygl.python.paramiko.proxycommand-injection-taint
    sock = paramiko.ProxyCommand("ssh -W %h:%p " + shlex.quote(jump))
    return sock


def proxy_constant():
    # ok: vygl.python.paramiko.proxycommand-injection-taint
    sock = paramiko.ProxyCommand("ssh -W %h:%p bastion.internal")
    return sock
