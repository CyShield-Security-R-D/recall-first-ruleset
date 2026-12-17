import asyncio
import os
import subprocess

from flask import Flask, request

app = Flask(__name__)


@app.route("/ping")
def ping():
    host = request.args.get("host")
    # ruleid: vygl.python.flask.command-injection
    os.system("ping -c 1 " + host)
    return "ok"


@app.route("/lookup")
def lookup():
    domain = request.form.get("domain")
    # ruleid: vygl.python.flask.command-injection
    subprocess.run("nslookup " + domain, shell=True)
    return "ok"


@app.route("/whois")
def whois():
    target = request.args.get("target")
    # ruleid: vygl.python.flask.command-injection
    os.popen("whois " + target)
    return "ok"


@app.route("/getoutput")
def getoutput():
    arg = request.get_json()["arg"]
    # ruleid: vygl.python.flask.command-injection
    return subprocess.getoutput("ls " + arg)


@app.route("/header")
def header():
    ua = request.headers.get("User-Agent")
    # ruleid: vygl.python.flask.command-injection
    os.system("echo " + ua)
    return "ok"


@app.route("/getstatus")
def getstatus():
    arg = request.args.get("arg")
    # ruleid: vygl.python.flask.command-injection
    return subprocess.getstatusoutput("ls " + arg)


@app.route("/spawn")
def spawn():
    prog = request.args.get("prog")
    # ruleid: vygl.python.flask.command-injection
    os.spawnvpe(os.P_WAIT, prog, [prog], os.environ)


@app.route("/posix-spawn")
def posix_spawn():
    prog = request.args.get("prog")
    # ruleid: vygl.python.flask.command-injection
    os.posix_spawnp(prog, [prog], os.environ)


@app.route("/async-shell")
def async_shell():
    cmd = request.args.get("cmd")
    # ruleid: vygl.python.flask.command-injection
    asyncio.create_subprocess_shell("echo " + cmd)
    return "ok"


@app.route("/interpreter")
def interpreter():
    code = request.args.get("code")
    # ruleid: vygl.python.flask.command-injection
    asyncio.create_subprocess_exec("python", "-c", code)
    return "ok"


@app.route("/startfile")
def startfile():
    path = request.args.get("path")
    # ruleid: vygl.python.flask.command-injection
    os.startfile(path)
    return "ok"


@app.route("/safe-ping")
def safe_ping():
    # ok: vygl.python.flask.command-injection
    subprocess.run(["ping", "-c", "1", "127.0.0.1"])
    return "ok"
