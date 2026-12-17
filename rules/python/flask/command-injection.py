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


@app.route("/generate")
def generate_project():
    project_name = request.args.get("name")
    # An argv list with a fixed program and no shell: the value is one argument.
    # ok: vygl.python.flask.command-injection
    subprocess.Popen(["tool", "generate", project_name])
    return "ok"


@app.route("/program")
def run_chosen_program():
    program = request.args.get("program")
    # ruleid: vygl.python.flask.command-injection
    subprocess.run([program, "--version"])
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["sh", "-c", program])
    return "ok"


# URL captures arrive as view-function parameters.
@app.route("/by-name/<name>/detail")
def by_captured_name(name):
    # ruleid: vygl.python.flask.command-injection
    os.system("ping -c 1 " + name)


@app.route("/by-id/<int:item_id>")
def by_integer_capture(item_id):
    # An int converter only admits digits.
    # ok: vygl.python.flask.command-injection
    os.system("ping -c 1 " + str(item_id))


def plain_helper(name):
    # Not a route handler: the parameter is not a URL capture.
    # ok: vygl.python.flask.command-injection
    os.system("ping -c 1 " + name)


@app.route("/program-list")
def run_program_from_list_variable():
    program = request.args.get("program")
    argv = [program, "--version"]
    # The program itself (first element of the list) comes from the request.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(argv)
    fixed = ["tool", "generate", request.args.get("name")]
    # ok: vygl.python.flask.command-injection
    subprocess.run(fixed)
    return "ok"


@app.route("/script-list")
def run_interpreter_list_variable():
    script = request.args.get("script")
    argv = ["bash", "-c", script]
    # The list variable starts with a fixed program, but that program is a shell.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(argv)
    return "ok"


@app.route("/wrapped-shell")
def run_wrapped_shell():
    script = request.args.get("script")
    # A shell behind a wrapper program still interprets the value.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["sudo", "bash", "-c", script])
    # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["bash", "-euc", script])
    # The same cluster on a program that is not an interpreter is an ordinary argument.
    # ok: vygl.python.flask.command-injection
    subprocess.run(["grep", "-rc", script, "/srv/logs"])
    # A remote shell runs its trailing arguments as a command line.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["ssh", "build-host", script])
    argv = ["docker", "exec", "worker"]
    argv += ["sh", "-c", script]
    # The list starts with a fixed program but is extended with a shell command.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(argv)
    # A wrapper handed the program to run.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["timeout", script, "--version"])
    # ok: vygl.python.flask.command-injection
    subprocess.run(["sudo", "systemctl", "restart", script])
    # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["sudo", "-u", "www", script])
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["timeout", "30", script, "--check"])
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(["env", "LC_ALL=C", script])
    # The program is appended to a list that so far holds only the wrapper and its options.
    wrapped = ["nice", "-n", "5"]
    wrapped.append(script)
    # ruleid: vygl.python.flask.command-injection
    subprocess.run(wrapped)
    # A fixed program after the wrapper options keeps the value a plain argument.
    # ok: vygl.python.flask.command-injection
    subprocess.run(["sudo", "-u", "www", "ls", script])
    fixed_wrapped = ["sudo", "systemctl", "status"]
    fixed_wrapped.append(script)
    # ok: vygl.python.flask.command-injection
    subprocess.run(fixed_wrapped)
    return "ok"
