import jinja2
from jinja2 import Environment, Template
from jinja2.sandbox import SandboxedEnvironment


def render_plain_template(src, ctx):
    # ruleid: vygl.python.jinja2.sandbox-not-used-for-untrusted-template
    return jinja2.Template(src).render(**ctx)


def render_bare_template(src, ctx):
    # ruleid: vygl.python.jinja2.sandbox-not-used-for-untrusted-template
    return Template(src).render(**ctx)


def render_plain_env(src, ctx):
    # ruleid: vygl.python.jinja2.sandbox-not-used-for-untrusted-template
    return jinja2.Environment().from_string(src).render(**ctx)


def render_bare_env(src, ctx):
    # ruleid: vygl.python.jinja2.sandbox-not-used-for-untrusted-template
    return Environment().from_string(src).render(**ctx)


def render_sandboxed(src, ctx):
    # ok: vygl.python.jinja2.sandbox-not-used-for-untrusted-template
    return SandboxedEnvironment().from_string(src).render(**ctx)
