import html

from pyramid.response import Response
from pyramid.view import view_config


@view_config(route_name="greet")
def greet(request):
    name = request.params.get("name")
    # ruleid: vygl.python.pyramid.response-reflected-xss
    return Response("<h1>Hello " + name + "</h1>", content_type="text/html")


@view_config(route_name="echo")
def echo(request):
    q = request.GET["q"]
    # ruleid: vygl.python.pyramid.response-reflected-xss
    return Response(body=f"<p>{q}</p>".encode(), content_type="text/html")


@view_config(route_name="match")
def match(request):
    slug = request.matchdict["slug"]
    # ruleid: vygl.python.pyramid.response-reflected-xss
    return Response(text="<div>" + slug + "</div>")


@view_config(route_name="assign")
def assign(request):
    note = request.params.get("note")
    resp = Response(content_type="text/html")
    # ruleid: vygl.python.pyramid.response-reflected-xss
    resp.text = "<span>" + note + "</span>"
    return resp


@view_config(route_name="header")
def header(request):
    ref = request.headers.get("Referer")
    # ruleid: vygl.python.pyramid.response-reflected-xss
    return Response("<p>" + ref + "</p>", content_type="text/html")


@view_config(route_name="safe")
def safe(request):
    name = request.params.get("name")
    # ok: vygl.python.pyramid.response-reflected-xss
    return Response("<h1>Hello " + html.escape(name) + "</h1>", content_type="text/html")
