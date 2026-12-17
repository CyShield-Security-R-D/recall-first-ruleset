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
