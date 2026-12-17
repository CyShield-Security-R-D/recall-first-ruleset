"""Repair example for vygl.python.flask.send-file-path-traversal -- VULNERABLE version.

Serves documents from a base directory; the requested name is joined onto it.
"""
import os

from flask import Flask, abort, request, send_file


def create_app(base_dir: str) -> Flask:
    app = Flask(__name__)

    @app.route("/docs")
    def document():
        name = request.args.get("name", "")
        path = os.path.join(base_dir, name)
        if not os.path.isfile(path):
            abort(404)
        return send_file(path)

    return app
