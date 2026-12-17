from django.utils.safestring import mark_safe, SafeString
from django.utils.html import format_html, escape


def render_greeting(request):
    name = request.GET.get("name")
    # ruleid: vygl.python.django.format-html-unescaped-xss
    return mark_safe("<h1>Hello " + name + "</h1>")


def render_bio(request):
    bio = request.POST.get("bio")
    # ruleid: vygl.python.django.format-html-unescaped-xss
    html = mark_safe(f"<div>{bio}</div>")
    return html


def render_safestring(request):
    raw = request.data.get("html")
    # ruleid: vygl.python.django.format-html-unescaped-xss
    return SafeString("<span>" + raw + "</span>")


def render_format_html(request):
    fmt = request.GET.get("tpl")
    # ruleid: vygl.python.django.format-html-unescaped-xss
    return format_html(fmt, "x")


def render_static():
    # ok: vygl.python.django.format-html-unescaped-xss
    return mark_safe("<h1>Welcome</h1>")


def render_format_html_safe(request):
    name = request.GET.get("name")
    # ok: vygl.python.django.format-html-unescaped-xss
    return format_html("<h1>Hello {}</h1>", name)


def render_escaped(request):
    name = request.GET.get("name")
    # ok: vygl.python.django.format-html-unescaped-xss
    return mark_safe("<h1>Hello " + escape(name) + "</h1>")
