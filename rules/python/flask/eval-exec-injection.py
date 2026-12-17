import ast

from flask import Flask, request

app = Flask(__name__)


@app.route("/calc")
def calc():
    expr = request.args.get("expr")
    # ruleid: vygl.python.flask.eval-exec-injection
    return str(eval(expr))


@app.route("/run", methods=["POST"])
def run():
    code = request.form.get("code")
    # ruleid: vygl.python.flask.eval-exec-injection
    exec(code)
    return "ok"


@app.route("/compile", methods=["POST"])
def compile_src():
    src = request.get_json()["src"]
    # ruleid: vygl.python.flask.eval-exec-injection
    compile(src, "<user>", "exec")
    return "ok"


@app.route("/import")
def dynamic_import():
    mod = request.args.get("module")
    # ruleid: vygl.python.flask.eval-exec-injection
    return str(__import__(mod))


@app.route("/safe")
def safe():
    data = request.args.get("data")
    # ok: vygl.python.flask.eval-exec-injection
    return str(ast.literal_eval(data))
