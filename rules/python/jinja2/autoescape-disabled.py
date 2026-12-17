from jinja2 import Environment, select_autoescape, FileSystemLoader
from jinja2.nativetypes import NativeEnvironment
from jinja2.sandbox import SandboxedEnvironment, ImmutableSandboxedEnvironment


def make_env_bare():
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return Environment(loader=FileSystemLoader("templates"))


def make_env_explicit_false():
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return Environment(loader=FileSystemLoader("templates"), autoescape=False)


def make_native_env():
    # NativeEnvironment renders native Python objects, not HTML: autoescape does not apply
    # ok: vygl.python.jinja2.autoescape-disabled
    return NativeEnvironment(loader=FileSystemLoader("templates"))


def make_sandboxed_env():
    # sandbox adopted as an SSTI fix in a module with no web framework (prompts, config, YAML)
    # ok: vygl.python.jinja2.autoescape-disabled
    return SandboxedEnvironment(loader=FileSystemLoader("templates"))


def make_immutable_sandboxed_env():
    # ok: vygl.python.jinja2.autoescape-disabled
    return ImmutableSandboxedEnvironment(loader=FileSystemLoader("templates"))


def make_env_autoescape_true():
    # ok: vygl.python.jinja2.autoescape-disabled
    return Environment(loader=FileSystemLoader("templates"), autoescape=True)


def make_env_select_autoescape():
    # ok: vygl.python.jinja2.autoescape-disabled
    return Environment(
        loader=FileSystemLoader("templates"),
        autoescape=select_autoescape(["html", "xml"]),
    )


def render_prompt(template_text, variables):
    # ok: vygl.python.jinja2.autoescape-disabled
    env = SandboxedEnvironment()
    return env.from_string(template_text).render(**variables)


# --- from here on the module is a web application: sandboxed environments render HTML ---
from flask import Flask, request
import jinja2.sandbox

app = Flask(__name__)


def make_sandboxed_env_web():
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return SandboxedEnvironment(loader=FileSystemLoader("templates"))


def make_immutable_sandboxed_env_web():
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return ImmutableSandboxedEnvironment(loader=FileSystemLoader("templates"))


def make_qualified_sandboxed_env_web():
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return jinja2.sandbox.SandboxedEnvironment(autoescape=False)


def make_sandboxed_env_web_autoescaped():
    # ok: vygl.python.jinja2.autoescape-disabled
    return SandboxedEnvironment(loader=FileSystemLoader("templates"), autoescape=True)


def make_sandboxed_env_web_select():
    # ok: vygl.python.jinja2.autoescape-disabled
    return jinja2.sandbox.SandboxedEnvironment(autoescape=select_autoescape(["html"]))
