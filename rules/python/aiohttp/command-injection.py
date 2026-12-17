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
