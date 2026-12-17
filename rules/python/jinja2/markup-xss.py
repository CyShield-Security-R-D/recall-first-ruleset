import html

import bleach
import markupsafe
import jinja2
from markupsafe import Markup, escape
from flask import request


def markup_concat():
    bio = request.args.get("bio")
    # ruleid: vygl.python.jinja2.markup-xss
    return markupsafe.Markup("<div>" + bio + "</div>")


def markup_bare():
    text = request.form.get("text")
    # ruleid: vygl.python.jinja2.markup-xss
    return Markup(text)


def markup_legacy_jinja2():
    text = request.values.get("text")
    # ruleid: vygl.python.jinja2.markup-xss
    return jinja2.Markup(text)


def markup_from_input():
    text = input("html> ")
    # ruleid: vygl.python.jinja2.markup-xss
    return Markup(text)


def markup_sanitized_bleach():
    bio = request.args.get("bio")
    clean = bleach.clean(bio)
    # ok: vygl.python.jinja2.markup-xss
    return Markup(clean)


def markup_escaped():
    bio = request.args.get("bio")
    # ok: vygl.python.jinja2.markup-xss
    return Markup(html.escape(bio))


def markup_static():
    # ok: vygl.python.jinja2.markup-xss
    return Markup("<b>static</b>")
