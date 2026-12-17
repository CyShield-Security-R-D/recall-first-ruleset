from flask import Flask, current_app, redirect, request, url_for

portal = Flask(__name__)


def deliver(recipient, body):
    current_app.extensions["mailer"].send(recipient, body)


@portal.route("/account/recover", methods=["POST"])
def recover_account():
    code = current_app.tokens.issue(request.form["email"])
    # ruleid: vygl.python.flask.host-header-injection
    recovery_link = "https://" + request.host + "/account/recover/" + code
    deliver(request.form["email"], recovery_link)
    return "", 204


@portal.route("/invite/<team>")
def invite(team):
    origin = request.headers.get("X-Forwarded-Host", "portal.internal")
    # ruleid: vygl.python.flask.host-header-injection
    join_url = f"https://{origin}/teams/{team}/join"
    return {"join": join_url}


@portal.route("/share/<int:doc>")
def share(doc):
    base = request.url_root
    # ruleid: vygl.python.flask.host-header-injection
    return {"permalink": "{}documents/{}".format(base, doc)}


@portal.route("/account/recover-safe", methods=["POST"])
def recover_account_safe():
    code = current_app.tokens.issue(request.form["email"])
    # ok: vygl.python.flask.host-header-injection
    recovery_link = "https://" + current_app.config["CANONICAL_HOST"] + "/account/recover/" + code
    deliver(request.form["email"], recovery_link)
    return "", 204


@portal.route("/invite-safe/<team>")
def invite_safe(team):
    # ok: vygl.python.flask.host-header-injection
    join_url = url_for("invite", team=team, _external=False)
    # ok: vygl.python.flask.host-header-injection
    banner = "Welcome to %s" % team
    return redirect(join_url)
