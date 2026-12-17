import os

import jinja2
from jinja2 import Environment
from jinja2.sandbox import SandboxedEnvironment
from flask import request


def render_with_plain_env():
    tpl = request.args.get("tpl")
    # ruleid: vygl.python.jinja2.environment-from-string-untrusted
    return jinja2.Environment().from_string(tpl).render()


def render_with_bare_env():
    tpl = request.form.get("tpl")
    # ruleid: vygl.python.jinja2.environment-from-string-untrusted
    return Environment().from_string(tpl).render()


def render_with_env_from_input():
    tpl = input("template> ")
    # ruleid: vygl.python.jinja2.environment-from-string-untrusted
    return Environment(autoescape=True).from_string(tpl).render()


def render_with_env_from_environ():
    tpl = os.environ.get("TPL")
    # ruleid: vygl.python.jinja2.environment-from-string-untrusted
    return jinja2.Environment().from_string(tpl).render()


def render_with_sandbox():
    tpl = request.args.get("tpl")
    # ok: vygl.python.jinja2.environment-from-string-untrusted
    return SandboxedEnvironment().from_string(tpl).render()
