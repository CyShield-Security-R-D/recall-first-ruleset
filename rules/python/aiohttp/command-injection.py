import asyncio
import os
import shlex
import subprocess

from aiohttp import web


async def ping_system(request):
    host = request.query.get("host")
    # ruleid: vygl.python.aiohttp.command-injection
    os.system("ping -c1 " + host)
    return web.Response(text="ok")


async def run_shell_subprocess(request):
    cmd = request.query["cmd"]
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.Popen(cmd, shell=True)
    return web.Response(text="ok")


async def run_async_shell(request):
    target = request.match_info["target"]
    # ruleid: vygl.python.aiohttp.command-injection
    proc = await asyncio.create_subprocess_shell("nslookup " + target)
    await proc.wait()
    return web.Response(text="ok")


async def run_popen(request):
    body = await request.json()
    # ruleid: vygl.python.aiohttp.command-injection
    os.popen(body["cmd"])
    return web.Response(text="ok")


async def getoutput_sink(request):
    arg = request.query.get("arg")
    # ruleid: vygl.python.aiohttp.command-injection
    return web.Response(text=subprocess.getoutput("ls " + arg))


async def exec_sink(request):
    prog = request.match_info["prog"]
    # ruleid: vygl.python.aiohttp.command-injection
    os.execvpe(prog, [prog], os.environ)
    return web.Response(text="ok")


async def spawn_sink(request):
    prog = request.query["prog"]
    # ruleid: vygl.python.aiohttp.command-injection
    os.spawnv(os.P_WAIT, prog, [prog])
    return web.Response(text="ok")


async def interpreter_exec(request):
    code = request.query.get("code")
    # ruleid: vygl.python.aiohttp.command-injection
    await asyncio.create_subprocess_exec("python", "-c", code)
    return web.Response(text="ok")


async def header_cmd(request):
    ua = request.headers.get("X-Cmd")
    # ruleid: vygl.python.aiohttp.command-injection
    os.system("echo " + ua)
    return web.Response(text="ok")


async def ping_safe(request):
    host = request.query.get("host")
    safe = shlex.quote(host)
    # ok: vygl.python.aiohttp.command-injection
    os.system("ping -c1 " + safe)
    return web.Response(text="ok")


async def generate_project(request):
    project_name = request.query.get("name")
    # An argv list with a fixed program and no shell: the value is one argument.
    # ok: vygl.python.aiohttp.command-injection
    subprocess.Popen(["tool", "generate", project_name])
    return web.Response(text="ok")


async def run_chosen_program(request):
    program = request.query.get("program")
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run([program, "--version"])
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["sh", "-c", program])
    return web.Response(text="ok")


async def run_program_from_list_variable(request):
    program = request.query.get("program")
    argv = [program, "--version"]
    # The program itself (first element of the list) comes from the request.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(argv)
    fixed = ["tool", "generate", request.query.get("name")]
    # ok: vygl.python.aiohttp.command-injection
    subprocess.run(fixed)
    return web.Response(text="ok")


async def run_interpreter_list_variable(request):
    script = request.query.get("script")
    argv = ["bash", "-c", script]
    # The list variable starts with a fixed program, but that program is a shell.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(argv)
    return web.Response(text="ok")


async def run_wrapped_shell(request):
    script = request.query.get("script")
    # A shell behind a wrapper program still interprets the value.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["sudo", "bash", "-c", script])
    # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["bash", "-euc", script])
    # The same cluster on a program that is not an interpreter is an ordinary argument.
    # ok: vygl.python.aiohttp.command-injection
    subprocess.run(["grep", "-rc", script, "/srv/logs"])
    # A remote shell runs its trailing arguments as a command line.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["ssh", "build-host", script])
    argv = ["docker", "exec", "worker"]
    argv += ["sh", "-c", script]
    # The list starts with a fixed program but is extended with a shell command.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(argv)
    # A wrapper handed the program to run.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["timeout", script, "--version"])
    # ok: vygl.python.aiohttp.command-injection
    subprocess.run(["sudo", "systemctl", "restart", script])
    # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["sudo", "-u", "www", script])
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["timeout", "30", script, "--check"])
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(["env", "LC_ALL=C", script])
    # The program is appended to a list that so far holds only the wrapper and its options.
    wrapped = ["nice", "-n", "5"]
    wrapped.append(script)
    # ruleid: vygl.python.aiohttp.command-injection
    subprocess.run(wrapped)
    # A fixed program after the wrapper options keeps the value a plain argument.
    # ok: vygl.python.aiohttp.command-injection
    subprocess.run(["sudo", "-u", "www", "ls", script])
    fixed_wrapped = ["sudo", "systemctl", "status"]
    fixed_wrapped.append(script)
    # ok: vygl.python.aiohttp.command-injection
    subprocess.run(fixed_wrapped)
    return web.Response(text="ok")
