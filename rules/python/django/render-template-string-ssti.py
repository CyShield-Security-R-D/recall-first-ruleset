from django.template import Template, Context, Engine
from django.template.loader import get_template, render_to_string
from django.shortcuts import render


def render_dynamic(request):
    tpl_src = request.GET.get("template")
    # ruleid: vygl.python.django.render-template-string-ssti
    tpl = Template(tpl_src)
    return tpl.render(Context({}))


def render_from_string(request):
    body = request.POST.get("body")
    engine = Engine.get_default()
    # ruleid: vygl.python.django.render-template-string-ssti
    return engine.from_string(body).render(Context({}))


def render_dynamic_name(request):
    page = request.GET.get("page")
    # ruleid: vygl.python.django.render-template-string-ssti
    return render(request, page, {})


def get_dynamic_template(request):
    tpl_name = request.GET.get("tpl")
    # ruleid: vygl.python.django.render-template-string-ssti
    return get_template(tpl_name)


def render_str_dynamic(request):
    name = request.POST.get("name")
    # ruleid: vygl.python.django.render-template-string-ssti
    return render_to_string(name, {})


def render_static(request):
    name = request.GET.get("name")
    # ok: vygl.python.django.render-template-string-ssti
    return render(request, "greeting.html", {"name": name})
