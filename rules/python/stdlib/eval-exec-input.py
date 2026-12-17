import ast
import code
import codeop
import os
import sys

from flask import request as flask_request


def calc_from_argv():
    expr = sys.argv[1]
    # ruleid: vygl.python.stdlib.eval-exec-input
    return eval(expr)


def run_from_stdin():
    src = sys.stdin.read()
    # ruleid: vygl.python.stdlib.eval-exec-input
    exec(src)


def compile_from_env():
    src = os.environ.get("USER_SCRIPT")
    # ruleid: vygl.python.stdlib.eval-exec-input
    compile(src, "<user>", "exec")


def flask_eval():
    expr = flask_request.args.get("expr")
    # ruleid: vygl.python.stdlib.eval-exec-input
    return eval(expr, {}, {})


def flask_exec():
    body = flask_request.get_json()
    # ruleid: vygl.python.stdlib.eval-exec-input
    exec(body, {}, {})


def django_import(request):
    name = request.GET.get("module")
    # ruleid: vygl.python.stdlib.eval-exec-input
    __import__(name)


def fastapi_compile(request):
    src = request.query_params["src"]
    # ruleid: vygl.python.stdlib.eval-exec-input
    compile(src, "<user>", "exec")


async def starlette_eval(request):
    payload = await request.body()
    # ruleid: vygl.python.stdlib.eval-exec-input
    eval(payload)


async def aiohttp_exec(request):
    src = await request.text()
    # ruleid: vygl.python.stdlib.eval-exec-input
    exec(src)


class TornadoHandler:
    def post(self):
        snippet = self.get_argument("snippet")
        # ruleid: vygl.python.stdlib.eval-exec-input
        code.InteractiveInterpreter().runsource(snippet)


def codeop_eval():
    line = sys.stdin.readline()
    # ruleid: vygl.python.stdlib.eval-exec-input
    codeop.compile_command(line)


def env_eval():
    cfg = os.getenv("EXPR")
    # ruleid: vygl.python.stdlib.eval-exec-input
    eval(cfg)


def safe_literal_eval():
    expr = flask_request.args.get("data")
    # ok: vygl.python.stdlib.eval-exec-input
    return ast.literal_eval(expr)


def safe_constant_eval():
    # ok: vygl.python.stdlib.eval-exec-input
    return eval("1 + 2")


def from_pipe(pipe):
    # multiprocessing Pipe .recv() is not a network socket. The old rule sourced
    # `$SOCK.recv(...)` on any receiver; anchored to socket-like names it does
    # not, so this local-IPC read is not flagged.
    src = pipe.recv()
    # ok: vygl.python.stdlib.eval-exec-input
    return eval(src)
