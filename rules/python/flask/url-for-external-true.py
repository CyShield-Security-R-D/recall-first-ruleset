from flask import Flask, redirect, request, url_for
import flask

helpdesk = Flask(__name__)


@helpdesk.route("/tickets/<int:ticket_no>/notify")
def notify_watchers(ticket_no):
    # ruleid: vygl.python.flask.url-for-external-true
    ticket_link = url_for("show_ticket", ticket_no=ticket_no, _external=True)
    helpdesk.extensions["outbox"].queue(subject="Ticket updated", body=ticket_link)
    return "", 202


@helpdesk.route("/unsubscribe-link")
def unsubscribe_link():
    wants_absolute = request.args.get("absolute") == "1"
    # ruleid: vygl.python.flask.url-for-external-true
    return {"href": flask.url_for("unsubscribe", _external=wants_absolute)}


@helpdesk.route("/feed.xml")
def feed():
    # ruleid: vygl.python.flask.url-for-external-true
    self_ref = flask.url_for("feed", _external=True, _scheme="https")
    return flask.render_template("feed.xml", self_ref=self_ref)


@helpdesk.route("/tickets/<int:ticket_no>")
def show_ticket(ticket_no):
    # ok: vygl.python.flask.url-for-external-true
    back = url_for("list_tickets", page=1)
    return flask.render_template("ticket.html", ticket_no=ticket_no, back=back)


@helpdesk.route("/tickets")
def list_tickets():
    # ok: vygl.python.flask.url-for-external-true
    return redirect(flask.url_for("show_ticket", ticket_no=1, _external=False))
