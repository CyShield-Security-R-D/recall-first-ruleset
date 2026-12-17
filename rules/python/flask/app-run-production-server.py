import os

from flask import Flask

site = Flask(__name__)
metrics = Flask("metrics")


@site.route("/healthz")
def healthz():
    return {"status": "up", "release": os.environ.get("RELEASE_TAG", "dev")}


@metrics.route("/counters")
def counters():
    return {"requests_served": site.config.get("REQUESTS_SERVED", 0)}


def serve_site():
    # ruleid: vygl.python.flask.app-run-production-server
    site.run(host="0.0.0.0", port=8080, debug=True)


def serve_metrics():
    # ruleid: vygl.python.flask.app-run-production-server
    metrics.run(port=9100, use_reloader=True)


def serve_default():
    # ruleid: vygl.python.flask.app-run-production-server
    site.run()


def serve_quietly():
    site.config["REQUESTS_SERVED"] = 0
    # ok: vygl.python.flask.app-run-production-server
    site.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")))


def serve_no_debugger():
    # ok: vygl.python.flask.app-run-production-server
    metrics.run(port=9100, debug=False, use_reloader=True)


if __name__ == "__main__":
    # ok: vygl.python.flask.app-run-production-server
    site.run()
