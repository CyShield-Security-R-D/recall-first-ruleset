import re

import flask
from flask import request

app = flask.Flask(__name__)


@app.route("/search")
def search():
    pattern = request.args.get("pattern")
    # ruleid: vygl.python.stdlib.redos-tainted-pattern
    return bool(re.search(pattern, "some subject text"))


@app.route("/compile")
def compile_pat():
    pattern = request.form.get("pattern")
    # ruleid: vygl.python.stdlib.redos-tainted-pattern
    return re.compile(pattern)


def findall_view(request):
    pattern = request.GET.get("q")
    # ruleid: vygl.python.stdlib.redos-tainted-pattern
    return re.findall(pattern, "haystack")


@app.route("/safe")
def safe_search():
    term = request.args.get("term")
    escaped = re.escape(term)
    # ok: vygl.python.stdlib.redos-tainted-pattern
    return bool(re.search(escaped, "some subject text"))
