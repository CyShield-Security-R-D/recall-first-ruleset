import flask
from flask import Flask, request, session

app = Flask(__name__)


@app.route("/set-name")
def set_name():
    name = request.args.get("name")
    # ruleid: vygl.python.trustbound.flask-session-write
    session["name"] = name
    return "ok"


@app.route("/set-form")
def set_form():
    role = request.form["role"]
    # ruleid: vygl.python.trustbound.flask-session-write
    session["role"] = role
    return "ok"


@app.route("/set-json")
def set_json():
    data = request.get_json()
    # ruleid: vygl.python.trustbound.flask-session-write
    session["prefs"] = data
    return "ok"


@app.route("/update")
def update_session():
    body = request.get_json()
    # ruleid: vygl.python.trustbound.flask-session-write
    session.update(body)
    return "ok"


@app.route("/setdefault")
def setdefault_session():
    tz = request.args.get("tz")
    # ruleid: vygl.python.trustbound.flask-session-write
    session.setdefault("tz", tz)
    return "ok"


@app.route("/cookie")
def from_cookie():
    tracking = request.cookies.get("tid")
    # ruleid: vygl.python.trustbound.flask-session-write
    flask.session["tid"] = tracking
    return "ok"


@app.route("/header")
def from_header():
    lang = request.headers.get("Accept-Language")
    # ruleid: vygl.python.trustbound.flask-session-write
    session["lang"] = lang
    return "ok"


@app.route("/safe-derived")
def safe_derived():
    # Server-derived value, not request data — safe.
    import uuid
    # ok: vygl.python.trustbound.flask-session-write
    session["csrf"] = uuid.uuid4().hex
    return "ok"


@app.route("/safe-read")
def safe_read():
    # Reading from the session is not a sink.
    name = request.args.get("name")
    current = session.get("name")
    # ok: vygl.python.trustbound.flask-session-write
    session["last"] = current
    return str(name)
