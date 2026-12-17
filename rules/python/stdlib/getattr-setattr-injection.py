import flask
from flask import request

app = flask.Flask(__name__)

ALLOWED_FIELDS = {"name", "email", "bio"}


class Profile:
    name = ""
    email = ""


@app.route("/get")
def read_field():
    field = request.args.get("field")
    profile = Profile()
    # ruleid: vygl.python.stdlib.getattr-setattr-injection
    return getattr(profile, field)


@app.route("/set")
def write_field():
    field = request.form.get("field")
    value = request.form.get("value")
    profile = Profile()
    # ruleid: vygl.python.stdlib.getattr-setattr-injection
    setattr(profile, field, value)
    return "ok"


@app.route("/del")
def delete_field():
    field = request.args.get("field")
    profile = Profile()
    # ruleid: vygl.python.stdlib.getattr-setattr-injection
    delattr(profile, field)
    return "ok"


def mass_update(request):
    data = request.json
    profile = Profile()
    # ruleid: vygl.python.stdlib.getattr-setattr-injection
    profile.__dict__.update(data)
    return profile


@app.route("/safe")
def safe_read():
    field = request.args.get("field")
    profile = Profile()
    if field not in ALLOWED_FIELDS:
        flask.abort(400)
    safe_name = field if field in ALLOWED_FIELDS else "name"
    # ok: vygl.python.stdlib.getattr-setattr-injection
    return getattr(profile, safe_name)


@app.route("/literal")
def literal_attribute_on_tainted_object():
    # The object derives from request data, but the attribute name is a constant:
    # the caller cannot choose which attribute is read or written.
    holder = build_holder(request.args.get("kind"))
    # ok: vygl.python.stdlib.getattr-setattr-injection
    resume = getattr(holder, "resume", None)
    # ok: vygl.python.stdlib.getattr-setattr-injection
    setattr(holder, "seen", request.args.get("seen"))
    return str(resume)
