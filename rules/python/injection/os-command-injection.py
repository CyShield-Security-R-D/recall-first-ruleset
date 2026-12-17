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


@app.route("/generate")
def generate_project():
    project_name = request.args.get("name")
    # An argv list with a fixed program and no shell: the value is one argument.
    # ok: vygl.python.injection.os-command-injection
    subprocess.Popen(["tool", "generate", project_name])
    return "ok"


@app.route("/program")
def run_chosen_program():
    program = request.args.get("program")
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run([program, "--version"])
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["sh", "-c", program])
    return "ok"


@app.route("/script-list")
def run_interpreter_list_variable():
    script = request.args.get("script")
    argv = ["bash", "-c", script]
    # The list variable starts with a fixed program, but that program is a shell.
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(argv)
    fixed = ["tool", "generate", script]
    # ok: vygl.python.injection.os-command-injection
    subprocess.run(fixed)
    return "ok"


@app.route("/program-list")
def run_program_from_list_variable():
    program = request.args.get("program")
    argv = [program, "--version"]
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(argv)
    return "ok"


@app.route("/wrapped-shell")
def run_wrapped_shell():
    script = request.args.get("script")
    # A shell behind a wrapper program still interprets the value.
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["sudo", "bash", "-c", script])
    # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["bash", "-euc", script])
    # The same cluster on a program that is not an interpreter is an ordinary argument.
    # ok: vygl.python.injection.os-command-injection
    subprocess.run(["grep", "-rc", script, "/srv/logs"])
    # A remote shell runs its trailing arguments as a command line.
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["ssh", "build-host", script])
    argv = ["docker", "exec", "worker"]
    argv += ["sh", "-c", script]
    # The list starts with a fixed program but is extended with a shell command.
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(argv)
    # A wrapper handed the program to run.
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["timeout", script, "--version"])
    # ok: vygl.python.injection.os-command-injection
    subprocess.run(["sudo", "systemctl", "restart", script])
    # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["sudo", "-u", "www", script])
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["timeout", "30", script, "--check"])
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(["env", "LC_ALL=C", script])
    # The program is appended to a list that so far holds only the wrapper and its options.
    wrapped = ["nice", "-n", "5"]
    wrapped.append(script)
    # ruleid: vygl.python.injection.os-command-injection
    subprocess.run(wrapped)
    # A fixed program after the wrapper options keeps the value a plain argument.
    # ok: vygl.python.injection.os-command-injection
    subprocess.run(["sudo", "-u", "www", "ls", script])
    fixed_wrapped = ["sudo", "systemctl", "status"]
    fixed_wrapped.append(script)
    # ok: vygl.python.injection.os-command-injection
    subprocess.run(fixed_wrapped)
    return "ok"
