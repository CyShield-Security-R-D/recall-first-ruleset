import html

from flask import request
from mako.lookup import TemplateLookup
from mako.template import Template


def render_keyword():
    name = request.args.get("name")
    tpl = Template("<h1>Hello ${name}</h1>")
    # ruleid: vygl.python.escaping.mako-render-reflected-xss
    return tpl.render(name=name)


def render_unicode_path():
    msg = request.form.get("msg")
    tpl = Template("<p>${msg}</p>")
    # ruleid: vygl.python.escaping.mako-render-reflected-xss
    return tpl.render_unicode(msg=msg)


def render_inline():
    q = request.args["q"]
    # ruleid: vygl.python.escaping.mako-render-reflected-xss
    return Template("<div>${q}</div>").render(q=q)


def render_lookup():
    bio = request.values.get("bio")
    lookup = TemplateLookup(directories=["."])
    # ruleid: vygl.python.escaping.mako-render-reflected-xss
    return lookup.get_template("profile.html").render(bio=bio)


def render_safe():
    name = request.args.get("name")
    safe = html.escape(name)
    tpl = Template("<h1>Hello ${name}</h1>")
    # ok: vygl.python.escaping.mako-render-reflected-xss
    return tpl.render(name=safe)


def render_static():
    tpl = Template("<h1>Welcome</h1>")
    # ok: vygl.python.escaping.mako-render-reflected-xss
    return tpl.render()
