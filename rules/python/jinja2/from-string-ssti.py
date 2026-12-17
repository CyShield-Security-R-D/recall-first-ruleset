import os
import sys

import jinja2
from jinja2 import Environment, Template
from jinja2.nativetypes import NativeEnvironment, NativeTemplate
from jinja2.sandbox import SandboxedEnvironment
from flask import request


def render_template_direct():
    tpl = request.args.get("tpl")
    # ruleid: vygl.python.jinja2.from-string-ssti
    return jinja2.Template(tpl).render()


def render_bare_template():
    tpl = request.form.get("tpl")
    # ruleid: vygl.python.jinja2.from-string-ssti
    return Template(tpl).render()


def render_env_from_string():
    tpl = request.values.get("tpl")
    env = Environment()
    # ruleid: vygl.python.jinja2.from-string-ssti
    return env.from_string(tpl).render()


def render_env_inline_from_string():
    tpl = request.args["tpl"]
    # ruleid: vygl.python.jinja2.from-string-ssti
    return jinja2.Environment().from_string(tpl).render()


def render_native_template():
    tpl = input("template> ")
    # ruleid: vygl.python.jinja2.from-string-ssti
    return NativeTemplate(tpl).render()


def render_native_env_from_string():
    tpl = os.environ.get("TPL")
    env = NativeEnvironment()
    # ruleid: vygl.python.jinja2.from-string-ssti
    return env.from_string(tpl).render()


def render_sandboxed_from_string():
    tpl = request.cookies.get("tpl")
    env = SandboxedEnvironment()
    # ruleid: vygl.python.jinja2.from-string-ssti
    return env.from_string(tpl).render()


def render_argv():
    tpl = sys.argv[1]
    # ruleid: vygl.python.jinja2.from-string-ssti
    return Template(tpl).render()


def safe_fixed_template():
    name = request.args.get("name")
    # ok: vygl.python.jinja2.from-string-ssti
    return Template("Hello {{ name }}!").render(name=name)


def render_fixed_source_with_context():
    # Recommended mitigation: template SOURCE is a constant, the untrusted value
    # is passed as a render() context variable (escaped, never evaluated).
    name = request.args.get("name")
    env = Environment(autoescape=True)
    # ok: vygl.python.jinja2.from-string-ssti
    return env.from_string("Hello {{ name }}!").render(name=name)
