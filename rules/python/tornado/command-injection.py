import asyncio
import os
import shlex
import subprocess

import tornado.web


class PingHandler(tornado.web.RequestHandler):
    def get(self):
        host = self.get_argument("host")
        # ruleid: vygl.python.tornado.command-injection
        os.system("ping -c 1 " + host)


class LookupHandler(tornado.web.RequestHandler):
    def post(self):
        domain = self.get_body_argument("domain")
        # ruleid: vygl.python.tornado.command-injection
        os.popen("nslookup " + domain)


class ShellHandler(tornado.web.RequestHandler):
    def get(self):
        cmd = self.get_query_argument("cmd")
        # ruleid: vygl.python.tornado.command-injection
        subprocess.Popen(cmd, shell=True)


class PathHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.path_args[0]
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run("cat /var/log/" + name, shell=True)


class GetOutputHandler(tornado.web.RequestHandler):
    def get(self):
        arg = self.get_argument("arg")
        # ruleid: vygl.python.tornado.command-injection
        self.write(subprocess.getoutput("ls " + arg))


class ExecHandler(tornado.web.RequestHandler):
    def get(self):
        prog = self.get_argument("prog")
        # ruleid: vygl.python.tornado.command-injection
        os.execvp(prog, [prog])


class SpawnHandler(tornado.web.RequestHandler):
    def get(self):
        prog = self.get_argument("prog")
        # ruleid: vygl.python.tornado.command-injection
        os.spawnlpe(os.P_WAIT, prog, prog)


class AsyncShellHandler(tornado.web.RequestHandler):
    async def get(self):
        cmd = self.get_argument("cmd")
        # ruleid: vygl.python.tornado.command-injection
        await asyncio.create_subprocess_shell("echo " + cmd)


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        host = self.get_argument("host")
        # ok: vygl.python.tornado.command-injection
        subprocess.run(["ping", "-c", "1", shlex.quote(host)])
