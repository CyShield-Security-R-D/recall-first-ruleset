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
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return NativeEnvironment(loader=FileSystemLoader("templates"))


def make_sandboxed_env():
    # ruleid: vygl.python.jinja2.autoescape-disabled
    return SandboxedEnvironment(loader=FileSystemLoader("templates"))


def make_immutable_sandboxed_env():
    # ruleid: vygl.python.jinja2.autoescape-disabled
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
