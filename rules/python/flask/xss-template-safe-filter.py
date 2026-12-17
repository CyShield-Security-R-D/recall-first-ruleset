import jinja2
from jinja2 import Environment, FileSystemLoader, Template, select_autoescape

loader = FileSystemLoader("templates")


def env_explicit_off():
    # ruleid: vygl.python.flask.xss-template-safe-filter
    return jinja2.Environment(loader=loader, autoescape=False)


def template_off():
    # ruleid: vygl.python.flask.xss-template-safe-filter
    return Template("<p>{{ x }}</p>", autoescape=False)


def env_defaulted():
    # ruleid: vygl.python.flask.xss-template-safe-filter
    return Environment(loader=loader)


def env_safe():
    # ok: vygl.python.flask.xss-template-safe-filter
    return jinja2.Environment(loader=loader, autoescape=select_autoescape(["html", "xml"]))


def env_safe_true():
    # ok: vygl.python.flask.xss-template-safe-filter
    return Environment(loader=loader, autoescape=True)
