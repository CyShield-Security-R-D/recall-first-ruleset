# Semantic tests for vygl.python.stdlib.open-path-traversal (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import os
import shutil

from django.http import HttpResponse
from flask import Flask, request

app = Flask(__name__)
BASE = "/srv/app/data"


@app.route("/read")
def flask_read():
    # ruleid: vygl.python.stdlib.open-path-traversal
    with open(os.path.join(BASE, request.args["f"])) as fh:
        return fh.read()


@app.route("/delete", methods=["POST"])
def flask_delete():
    # ruleid: vygl.python.stdlib.open-path-traversal
    os.remove(BASE + "/" + request.form["name"])
    return "ok"


def django_copy(request):
    # ruleid: vygl.python.stdlib.open-path-traversal
    shutil.copy(request.POST["src"], "/srv/app/backups/")
    return HttpResponse("ok")


@app.route("/basename")
def basename_only():
    # ok: vygl.python.stdlib.open-path-traversal
    with open(os.path.join(BASE, os.path.basename(request.args["f"]))) as fh:
        return fh.read()


@app.route("/contained")
def contained():
    path = os.path.realpath(os.path.join(BASE, request.args["f"]))
    if os.path.commonpath([path, BASE]) != BASE:
        return "denied", 403
    # todook: vygl.python.stdlib.open-path-traversal
    with open(path) as fh:
        return fh.read()


@app.route("/listing")
def listing():
    # ruleid: vygl.python.stdlib.open-path-traversal
    return "\n".join(os.listdir(os.path.join(BASE, request.args.get("dir", ""))))


@app.route("/static")
def static():
    # ok: vygl.python.stdlib.open-path-traversal
    with open(os.path.join(BASE, "motd.txt")) as fh:
        return fh.read()
