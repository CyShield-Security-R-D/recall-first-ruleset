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


class GenerateHandler(tornado.web.RequestHandler):
    def post(self):
        project_name = self.get_body_argument("name")
        # An argv list with a fixed program and no shell: the value is one argument.
        # ok: vygl.python.tornado.command-injection
        subprocess.Popen(["tool", "generate", project_name])


class ProgramHandler(tornado.web.RequestHandler):
    def get(self):
        program = self.get_argument("program")
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run([program, "--version"])
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["sh", "-c", program])


# URL regex captures arrive as parameters of the HTTP-verb methods.
class CapturedPathHandler(tornado.web.RequestHandler):
    def get(self, path):
        # ruleid: vygl.python.tornado.command-injection
        os.system("ping -c 1 " + path)

    def render_message(self, path):
        # Not an HTTP-verb method: the parameter is not a URL capture.
        # ok: vygl.python.tornado.command-injection
        os.system("ping -c 1 " + path)


class NotARequestHandler(object):
    def get(self, path):
        # ok: vygl.python.tornado.command-injection
        os.system("ping -c 1 " + path)


class ProgramListHandler(tornado.web.RequestHandler):
    def get(self):
        program = self.get_argument("program")
        argv = [program, "--version"]
        # The program itself (first element of the list) comes from the request.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(argv)
        fixed = ["tool", "generate", self.get_argument("name")]
        # ok: vygl.python.tornado.command-injection
        subprocess.run(fixed)


class InterpreterListHandler(tornado.web.RequestHandler):
    def post(self):
        script = self.get_body_argument("script")
        argv = ["bash", "-c", script]
        # The list variable starts with a fixed program, but that program is a shell.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(argv)


class WrappedShellHandler(tornado.web.RequestHandler):
    def post(self):
        script = self.get_body_argument("script")
        # A shell behind a wrapper program still interprets the value.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["sudo", "bash", "-c", script])
        # Clustered short options ending in c (-ec, -xc, -euc) are still "run this string".
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["bash", "-euc", script])
        # The same cluster on a program that is not an interpreter is an ordinary argument.
        # ok: vygl.python.tornado.command-injection
        subprocess.run(["grep", "-rc", script, "/srv/logs"])
        # A remote shell runs its trailing arguments as a command line.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["ssh", "build-host", script])
        argv = ["docker", "exec", "worker"]
        argv += ["sh", "-c", script]
        # The list starts with a fixed program but is extended with a shell command.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(argv)
        # A wrapper handed the program to run.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["timeout", script, "--version"])
        # ok: vygl.python.tornado.command-injection
        subprocess.run(["sudo", "systemctl", "restart", script])
        # The wrapper's own options (-u www, a duration, VAR=value) precede the program.
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["sudo", "-u", "www", script])
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["timeout", "30", script, "--check"])
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(["env", "LC_ALL=C", script])
        # The program is appended to a list that so far holds only the wrapper and its options.
        wrapped = ["nice", "-n", "5"]
        wrapped.append(script)
        # ruleid: vygl.python.tornado.command-injection
        subprocess.run(wrapped)
        # A fixed program after the wrapper options keeps the value a plain argument.
        # ok: vygl.python.tornado.command-injection
        subprocess.run(["sudo", "-u", "www", "ls", script])
        fixed_wrapped = ["sudo", "systemctl", "status"]
        fixed_wrapped.append(script)
        # ok: vygl.python.tornado.command-injection
        subprocess.run(fixed_wrapped)
