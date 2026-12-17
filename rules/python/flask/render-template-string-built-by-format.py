from flask import Flask, render_template_string, request
import flask

kiosk = Flask(__name__)

RECEIPT_TEMPLATE = "<h1>Receipt</h1><p>{{ buyer }} paid {{ total }}</p>"


@kiosk.route("/greet")
def greet():
    visitor = request.args.get("visitor", "guest")
    # ruleid: vygl.python.flask.render-template-string-built-by-format
    return render_template_string("<h2>Hello %s</h2>" % visitor)


@kiosk.route("/badge")
def badge():
    title = request.args.get("title", "")
    # ruleid: vygl.python.flask.render-template-string-built-by-format
    return flask.render_template_string(f"<span class='badge'>{title}</span>")


@kiosk.route("/notice")
def notice():
    # ruleid: vygl.python.flask.render-template-string-built-by-format
    markup = "<div class='notice'>{}</div>".format(request.args["text"])
    return render_template_string(markup)


@kiosk.route("/footer")
def footer():
    markup = "<footer>"
    # ruleid: vygl.python.flask.render-template-string-built-by-format
    markup += request.args.get("tagline", "")
    return render_template_string(markup, year=2024)


@kiosk.route("/receipt")
def receipt():
    buyer = request.args.get("buyer", "")
    # ok: vygl.python.flask.render-template-string-built-by-format
    return render_template_string(RECEIPT_TEMPLATE, buyer=buyer, total="12.50")


@kiosk.route("/motd")
def motd():
    # ok: vygl.python.flask.render-template-string-built-by-format
    return flask.render_template_string("<p>{{ message }}</p>", message=request.args.get("m"))


@kiosk.route("/legal")
def legal():
    page = "<section>"
    # ok: vygl.python.flask.render-template-string-built-by-format
    page += "<p>{{ company }} terms apply.</p></section>"
    return render_template_string(page, company="Kiosk Ltd")
