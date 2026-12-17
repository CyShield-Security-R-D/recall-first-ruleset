import jwt
from flask import Flask, request, session

app = Flask(__name__)


@app.route("/set-role")
def set_role():
    role = request.args.get("role")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    session["role"] = role
    return "ok"


@app.route("/set-admin")
def set_admin():
    admin = request.form.get("is_admin")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    session["is_admin"] = admin
    return "ok"


@app.route("/set-tenant")
def set_tenant():
    tenant = request.args.get("tenant")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    session["tenant"] = tenant
    return "ok"


def django_set_perms(request):
    perms = request.POST.get("permissions")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    request.session["permissions"] = perms
    return None


def set_user_attr(request, user):
    new_role = request.GET.get("role")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    user.role = new_role
    user.save()


@app.route("/token")
def issue_token():
    role = request.args.get("role")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    token = jwt.encode({"sub": "u1", "role": role}, "secret", algorithm="HS256")
    return token


@app.route("/flag")
def set_flag():
    val = request.args.get("beta")
    # ruleid: vygl.python.trustbound.authz-field-from-request
    app.config["BETA_ENABLED"] = val
    return "ok"


@app.route("/safe-derived")
def safe_derived():
    from flask_login import current_user

    # Authz attribute derived from the authenticated identity — trusted.
    # ok: vygl.python.trustbound.authz-field-from-request
    session["role"] = current_user.role
    return "ok"


@app.route("/safe-opaque")
def safe_opaque():
    # Storing an opaque, non-authz field is fine.
    name = request.args.get("display_name")
    # ok: vygl.python.trustbound.authz-field-from-request
    session["display_name"] = name
    return "ok"
