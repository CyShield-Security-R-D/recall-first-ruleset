import string

import flask
from flask import request

app = flask.Flask(__name__)

CONFIG = {"version": "1.0"}


@app.route("/greet")
def greet():
    template = request.args.get("template")
    # ruleid: vygl.python.stdlib.str-format-field-injection
    return template.format(user="alice", config=CONFIG)


@app.route("/render")
def render():
    template = request.form.get("template")
    # ruleid: vygl.python.stdlib.str-format-field-injection
    return template.format_map({"config": CONFIG})


def vformat_view(request):
    template = request.GET.get("tpl")
    fmt = string.Formatter()
    # ruleid: vygl.python.stdlib.str-format-field-injection
    return fmt.vformat(template, (), {"config": CONFIG})


@app.route("/safe")
def safe_greet():
    user = request.args.get("user")
    # ok: vygl.python.stdlib.str-format-field-injection
    return "Hello, {name}".format(name=user)
