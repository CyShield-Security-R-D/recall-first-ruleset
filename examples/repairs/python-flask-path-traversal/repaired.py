"""Repair example for vygl.python.flask.send-file-path-traversal -- REPAIRED version.

path-traversal#use-safe-serving-api: send_from_directory joins with werkzeug's
safe_join and answers 404 for anything that would leave base_dir.
"""
from flask import Flask, request, send_from_directory


def create_app(base_dir: str) -> Flask:
    app = Flask(__name__)

    @app.route("/docs")
    def document():
        name = request.args.get("name", "")
        return send_from_directory(base_dir, name)

    return app
