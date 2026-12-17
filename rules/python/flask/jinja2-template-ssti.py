import jinja2
from flask import Flask, request
from jinja2 import Environment, Template

app = Flask(__name__)
env = Environment()


@app.route("/render")
def render():
    name = request.args.get("name")
    # ruleid: vygl.python.flask.jinja2-template-ssti
    return Template("Hello " + name).render()


@app.route("/env")
def env_render():
    tmpl = request.form.get("tmpl")
    # ruleid: vygl.python.flask.jinja2-template-ssti
    return env.from_string(tmpl).render()


@app.route("/json", methods=["POST"])
def json_render():
    body = request.get_json()
    # ruleid: vygl.python.flask.jinja2-template-ssti
    return jinja2.Template(body["tmpl"]).render()


@app.route("/cookie")
def cookie_render():
    theme = request.cookies.get("theme")
    # ruleid: vygl.python.flask.jinja2-template-ssti
    return Template(theme).render()


@app.route("/safe")
def safe():
    name = request.args.get("name")
    # ok: vygl.python.flask.jinja2-template-ssti
    return Template("Hello {{ name }}").render(name=name)
