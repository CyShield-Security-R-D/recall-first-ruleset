import bleach
from jinja2 import Template


def render_safe_filter(bio):
    # ruleid: vygl.python.jinja2.safe-filter-on-untrusted
    src = "<div>{{ bio | safe }}</div>"
    return Template(src).render(bio=bio)


def render_safe_filter_nospace(comment):
    # ruleid: vygl.python.jinja2.safe-filter-on-untrusted
    src = "<p>{{ comment|safe }}</p>"
    return Template(src).render(comment=comment)


def render_autoescape_false(body):
    # ruleid: vygl.python.jinja2.safe-filter-on-untrusted
    src = "{% autoescape false %}{{ body }}{% endautoescape %}"
    return Template(src).render(body=body)


def render_escaped(bio):
    # ok: vygl.python.jinja2.safe-filter-on-untrusted
    src = "<div>{{ bio }}</div>"
    return Template(src).render(bio=bio)


def render_escaped_then_safe(bio):
    # ok: vygl.python.jinja2.safe-filter-on-untrusted
    src = "<div>{{ bio | e | safe }}</div>"
    return Template(src).render(bio=bio)


def render_forceescape_then_safe(comment):
    # ok: vygl.python.jinja2.safe-filter-on-untrusted
    src = "<p>{{ comment | forceescape | safe }}</p>"
    return Template(src).render(comment=comment)


def render_bleached(bio):
    # sanitised upstream in Python; a template-literal regex cannot see it
    # todook: vygl.python.jinja2.safe-filter-on-untrusted
    src = "<div>{{ bio | safe }}</div>"
    return Template(src).render(bio=bleach.clean(bio))
