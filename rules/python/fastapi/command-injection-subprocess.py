import asyncio
import os
import shlex
import subprocess

from fastapi import FastAPI, Request

app = FastAPI()


@app.get("/ping")
async def ping(host: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    return subprocess.run(f"ping -c1 {host}", shell=True, capture_output=True)


@app.get("/lookup")
async def lookup(domain: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    os.system("nslookup " + domain)
    return {"ok": True}


@app.get("/whois")
async def whois(domain: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    return os.popen("whois " + domain).read()


@app.get("/getout")
async def getout(domain: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    return subprocess.getoutput("dig " + domain)


@app.get("/async-cmd")
async def async_cmd(request: Request):
    target = request.query_params["t"]
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    proc = await asyncio.create_subprocess_shell(f"traceroute {target}")
    return {"pid": proc.pid}


@app.get("/exec")
async def exec_sink(prog: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    os.execvp(prog, [prog])


@app.get("/spawn")
async def spawn_sink(prog: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    os.spawnlp(os.P_WAIT, prog, prog)


@app.get("/interpreter")
async def interpreter(code: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    await asyncio.create_subprocess_exec("python", "-c", code)
    return {"ok": True}


@app.get("/check-call")
async def check_call_sink(arg: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.check_call("cat " + arg, shell=True)
    return {"ok": True}


@app.get("/safe-ping")
async def safe_ping(host: str):
    # ok: vygl.python.fastapi.command-injection-subprocess
    return subprocess.run(["ping", "-c1", "127.0.0.1"], shell=False, capture_output=True)


@app.get("/safe-quoted")
async def safe_quoted(host: str):
    safe = shlex.quote(host)
    # ok: vygl.python.fastapi.command-injection-subprocess
    return subprocess.getoutput("dig " + safe)


@app.get("/generate")
async def generate_project(name: str):
    # An argv list with a fixed program and no shell: the value is one argument.
    # ok: vygl.python.fastapi.command-injection-subprocess
    subprocess.Popen(["tool", "generate", name])
    return {"ok": True}


@app.get("/program")
async def run_chosen_program(program: str):
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run([program, "--version"])
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["sh", "-c", program])
    return {"ok": True}


@app.get("/program-list")
async def run_program_from_list_variable(program: str, name: str):
    argv = [program, "--version"]
    # The program itself (first element of the list) comes from the request.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(argv)
    fixed = ["tool", "generate", name]
    # ok: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(fixed)
    return {"ok": True}


@app.get("/script-list")
async def run_interpreter_list_variable(script: str):
    argv = ["bash", "-c", script]
    # The list variable starts with a fixed program, but that program is a shell.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(argv)
    return {"ok": True}


@app.get("/wrapped-shell")
async def run_wrapped_shell(script: str):
    # A shell behind a wrapper program still interprets the value.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["sudo", "bash", "-c", script])
    # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["bash", "-euc", script])
    # The same cluster on a program that is not an interpreter is an ordinary argument.
    # ok: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["grep", "-rc", script, "/srv/logs"])
    # A remote shell runs its trailing arguments as a command line.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["ssh", "build-host", script])
    argv = ["docker", "exec", "worker"]
    argv += ["sh", "-c", script]
    # The list starts with a fixed program but is extended with a shell command.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(argv)
    # A wrapper handed the program to run.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["timeout", script, "--version"])
    # ok: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["sudo", "systemctl", "restart", script])
    # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["sudo", "-u", "www", script])
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["timeout", "30", script, "--check"])
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["env", "LC_ALL=C", script])
    # The program is appended to a list that so far holds only the wrapper and its options.
    wrapped = ["nice", "-n", "5"]
    wrapped.append(script)
    # ruleid: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(wrapped)
    # A fixed program after the wrapper options keeps the value a plain argument.
    # ok: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(["sudo", "-u", "www", "ls", script])
    fixed_wrapped = ["sudo", "systemctl", "status"]
    fixed_wrapped.append(script)
    # ok: vygl.python.fastapi.command-injection-subprocess
    subprocess.run(fixed_wrapped)
    return {"ok": True}
