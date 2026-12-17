import jinja2
from jinja2 import Environment, Template


def fstring_template(name):
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return jinja2.Template(f"Hello {name}!").render()


def concat_prefix_template(name):
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return Template("Hello " + name + "!").render()


def concat_suffix_template(name):
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return Template(name + " is here").render()


def format_template(name):
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return Template("Hello {}!".format(name)).render()


def percent_template(name):
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return Template("Hello %s!" % name).render()


def env_from_string_fstring(name):
    env = Environment()
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return env.from_string(f"Hi {name}").render()


def env_from_string_concat(name):
    env = Environment()
    # ruleid: vygl.python.jinja2.template-source-string-built-from-input
    return env.from_string("prefix" + name).render()


def safe_constant_template(name):
    # ok: vygl.python.jinja2.template-source-string-built-from-input
    return Template("Hello {{ name }}!").render(name=name)
