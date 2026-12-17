import os

from flask import Flask, abort, send_file, send_from_directory
from werkzeug.utils import secure_filename

archive = Flask(__name__)
SCAN_ROOT = "/srv/archive/scans"


@archive.route("/scans/<path:scan_name>")
def fetch_scan(scan_name):
    # ruleid: vygl.python.flask.send-file-route-param-filename
    return send_file(os.path.join(SCAN_ROOT, scan_name))


@archive.route("/thumbs/<size>/<picture>")
def fetch_thumb(size, picture):
    location = SCAN_ROOT + "/thumbs/" + size + "/" + picture
    # ruleid: vygl.python.flask.send-file-route-param-filename
    return send_file(location, mimetype="image/png")


@archive.route("/clean/<picture>")
def fetch_cleaned(picture):
    leaf = secure_filename(picture)
    # ok: vygl.python.flask.send-file-route-param-filename
    return send_file(os.path.join(SCAN_ROOT, leaf))


@archive.route("/checked/<path:scan_name>")
def fetch_checked(scan_name):
    candidate = os.path.realpath(os.path.join(SCAN_ROOT, scan_name))
    if not candidate.startswith(SCAN_ROOT + os.sep):
        abort(404)
    # todook: vygl.python.flask.send-file-route-param-filename
    return send_file(candidate)


@archive.route("/dir/<path:scan_name>")
def fetch_via_directory(scan_name):
    # ok: vygl.python.flask.send-file-route-param-filename
    return send_from_directory(SCAN_ROOT, scan_name)


@archive.route("/manual")
def fetch_manual():
    # ok: vygl.python.flask.send-file-route-param-filename
    return send_file("/srv/archive/static/manual.pdf")
