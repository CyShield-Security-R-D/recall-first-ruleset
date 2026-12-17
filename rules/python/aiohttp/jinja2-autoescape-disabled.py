import aiohttp_jinja2
import jinja2
from aiohttp import web


def setup_autoescape_off(app):
    # ruleid: vygl.python.aiohttp.jinja2-autoescape-disabled
    aiohttp_jinja2.setup(
        app,
        loader=jinja2.FileSystemLoader("templates"),
        autoescape=False,
    )


def build_env():
    # ruleid: vygl.python.aiohttp.jinja2-autoescape-disabled
    return jinja2.Environment(loader=jinja2.FileSystemLoader("templates"), autoescape=False)


def setup_safe(app):
    # ok: vygl.python.aiohttp.jinja2-autoescape-disabled
    aiohttp_jinja2.setup(app, loader=jinja2.FileSystemLoader("templates"), autoescape=True)


def build_env_safe():
    # Mitigated: escaping left on via the idiomatic select_autoescape helper.
    # ok: vygl.python.aiohttp.jinja2-autoescape-disabled
    return jinja2.Environment(
        loader=jinja2.FileSystemLoader("templates"),
        autoescape=jinja2.select_autoescape(["html", "xml"]),
    )


def setup_select_autoescape(app):
    # ok: vygl.python.aiohttp.jinja2-autoescape-disabled
    aiohttp_jinja2.setup(
        app,
        loader=jinja2.FileSystemLoader("templates"),
        autoescape=jinja2.select_autoescape(default_for_string=True),
    )
