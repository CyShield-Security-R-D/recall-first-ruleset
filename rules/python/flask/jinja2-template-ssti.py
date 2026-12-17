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


from jinja2.sandbox import SandboxedEnvironment

sandbox = SandboxedEnvironment()


@app.route("/sandboxed")
def sandboxed():
    src = request.args.get("template")
    # Compiled through a sandboxed environment: the documented mitigation.
    # ok: vygl.python.flask.jinja2-template-ssti
    return sandbox.from_string(src).render()


@app.route("/sandboxed-inline")
def sandboxed_inline():
    src = request.args.get("template")
    # ok: vygl.python.flask.jinja2-template-ssti
    return SandboxedEnvironment().from_string(src).render()


@app.route("/not-sandboxed")
def not_sandboxed():
    src = request.args.get("template")
    # The module-level `env` is a plain Environment.
    # ruleid: vygl.python.flask.jinja2-template-ssti
    return env.from_string(src).render()


@app.route("/rebound")
def rebound_environment():
    src = request.args.get("template")
    renderer = SandboxedEnvironment()
    if request.args.get("fast"):
        pass
    renderer = jinja2.Environment()
    # The name no longer refers to the sandbox.
    # ruleid: vygl.python.flask.jinja2-template-ssti
    return renderer.from_string(src).render()
