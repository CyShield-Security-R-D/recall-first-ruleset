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
