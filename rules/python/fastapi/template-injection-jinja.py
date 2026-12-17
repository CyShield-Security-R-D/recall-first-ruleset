import string

import mako.template
from fastapi import FastAPI, Request
from jinja2 import Environment, Template
from markupsafe import escape

app = FastAPI()
env = Environment()
GREETING = Template("Hello {{ name }}")


@app.get("/render")
async def render(tpl: str):
    # ruleid: vygl.python.fastapi.template-injection-jinja
    return Template(tpl).render()


@app.get("/render-env")
async def render_env(tpl: str):
    # ruleid: vygl.python.fastapi.template-injection-jinja
    return env.from_string(tpl).render()


@app.get("/render-mako")
async def render_mako(tpl: str):
    # ruleid: vygl.python.fastapi.template-injection-jinja
    return mako.template.Template(tpl).render()


@app.post("/render-compile")
async def render_compile(request: Request):
    src = request.query_params["tpl"]
    # ruleid: vygl.python.fastapi.template-injection-jinja
    return env.compile(src)


@app.get("/safe-render")
async def safe_render(name: str):
    # ok: vygl.python.fastapi.template-injection-jinja
    return GREETING.render(name=name)


@app.get("/render-context")
async def render_context(name: str):
    # ok: vygl.python.fastapi.template-injection-jinja
    return Template("Hello {{ name }}").render(name=escape(name))


@app.get("/substitute-context")
async def substitute_context(name: str):
    # ok: vygl.python.fastapi.template-injection-jinja
    return string.Template("Hello $name").substitute(name=name)


from jinja2.sandbox import SandboxedEnvironment

SANDBOX = SandboxedEnvironment()


@app.get("/sandboxed")
async def sandboxed(template: str):
    # Compiled through a sandboxed environment: the documented mitigation.
    # ok: vygl.python.fastapi.template-injection-jinja
    return SANDBOX.from_string(template).render()


@app.get("/sandboxed-inline")
async def sandboxed_inline(template: str):
    # ok: vygl.python.fastapi.template-injection-jinja
    return SandboxedEnvironment().from_string(template).render()


class PromptBuilder:
    def __init__(self):
        self._env = SandboxedEnvironment()
        self._plain = Environment()

    def build(self, request: Request):
        template = request.query_params.get("template")
        # ok: vygl.python.fastapi.template-injection-jinja
        compiled = self._env.from_string(template)
        # A plain Environment held on the same object is not a sandbox.
        # ruleid: vygl.python.fastapi.template-injection-jinja
        other = self._plain.from_string(template)
        return compiled, other


PLAIN = Environment()


@app.get("/not-sandboxed")
async def not_sandboxed(template: str):
    # ruleid: vygl.python.fastapi.template-injection-jinja
    return PLAIN.from_string(template).render()


@app.get("/rebound")
async def rebound_environment(template: str):
    renderer = SandboxedEnvironment()
    renderer = Environment()
    # The name no longer refers to the sandbox.
    # ruleid: vygl.python.fastapi.template-injection-jinja
    return renderer.from_string(template).render()
