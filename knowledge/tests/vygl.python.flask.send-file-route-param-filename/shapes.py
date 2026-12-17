# Semantic tests for vygl.python.flask.send-file-route-param-filename (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import os

from flask import Blueprint, Flask, abort, send_file, send_from_directory
from werkzeug.utils import secure_filename

app = Flask(__name__)
bp = Blueprint("files", __name__)
BASE = "/srv/app/files"


@app.route("/files/<path:name>")
def download(name):
    # ruleid: vygl.python.flask.send-file-route-param-filename
    return send_file(os.path.join(BASE, name))


@bp.route("/reports/<name>")
def report(name):
    # ruleid: vygl.python.flask.send-file-route-param-filename
    return send_file(BASE + "/reports/" + name)


@app.route("/safe/<path:name>")
def safe(name):
    # ok: vygl.python.flask.send-file-route-param-filename
    return send_from_directory(BASE, name)


@app.route("/secure/<name>")
def secure(name):
    clean = secure_filename(name)
    if not clean:
        abort(400)
    # ok: vygl.python.flask.send-file-route-param-filename
    return send_file(os.path.join(BASE, clean))


@app.route("/invoice/<int:number>")
def invoice(number):
    # todook: vygl.python.flask.send-file-route-param-filename
    return send_file(f"{BASE}/invoices/{number}.pdf")


@app.get("/shortcut/<path:name>")
def shortcut(name):
    # todoruleid: vygl.python.flask.send-file-route-param-filename
    return send_file(os.path.join(BASE, name))


@app.route("/raw/<path:name>")
def raw_open(name):
    # todoruleid: vygl.python.flask.send-file-route-param-filename
    with open(os.path.join(BASE, name)) as f:
        return f.read()


@app.route("/static-report")
def static_report():
    # ok: vygl.python.flask.send-file-route-param-filename
    return send_file(os.path.join(BASE, "summary.pdf"))
