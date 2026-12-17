import os
import shlex

import sh
from flask import Flask, request
from plumbum import local

app = Flask(__name__)


@app.route("/plumbum-prog")
def plumbum_prog():
    prog = request.args.get("prog")
    # ruleid: vygl.python.plumbum.command-injection
    cmd = local[prog]
    return cmd()


@app.route("/sh-bash")
def sh_bash():
    payload = request.args.get("q")
    # ruleid: vygl.python.plumbum.command-injection
    return sh.bash("-c", payload)


@app.route("/sh-command")
def sh_command():
    prog = request.form.get("prog")
    # ruleid: vygl.python.plumbum.command-injection
    runner = sh.Command(prog)
    return runner()


@app.route("/sh-sh")
def sh_sh():
    code = request.args["code"]
    # ruleid: vygl.python.plumbum.command-injection
    return sh.sh("-c", code)


def env_plumbum():
    prog = os.environ.get("HELPER")
    # ruleid: vygl.python.plumbum.command-injection
    return local[prog]()


@app.route("/safe")
def safe_plumbum():
    arg = request.args.get("arg")
    # ok: vygl.python.plumbum.command-injection
    ls = local["ls"]
    return ls("-l", shlex.quote(arg))


@app.route("/plumbum-fixed")
def plumbum_fixed_command():
    # The command line is chosen by the application; the request value only
    # sets how long to wait for it.
    wait = request.args.get("wait")
    command = pick_health_command()
    # ok: vygl.python.plumbum.command-injection
    return remote_machine.run(command, timeout=wait)
