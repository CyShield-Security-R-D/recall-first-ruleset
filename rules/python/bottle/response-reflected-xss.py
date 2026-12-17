import html

from bottle import SimpleTemplate, request, response, route, template


@route("/greet")
def greet():
    name = request.query.get("name")
    # ruleid: vygl.python.bottle.response-reflected-xss
    return template("<h1>Hello " + name + "</h1>")


@route("/echo")
def echo():
    msg = request.forms.get("msg")
    # ruleid: vygl.python.bottle.response-reflected-xss
    return template("<p>{{m}}</p>".replace("m", msg))


@route("/render")
def render():
    q = request.params.get("q")
    tpl = SimpleTemplate("<div>" + q + "</div>")
    # ruleid: vygl.python.bottle.response-reflected-xss
    return tpl.render()


@route("/assign")
def assign():
    note = request.query.get("note")
    response.content_type = "text/html"
    # ruleid: vygl.python.bottle.response-reflected-xss
    response.body = "<span>" + note + "</span>"


@route("/cookie")
def cookie():
    last = request.get_cookie("last")
    # ruleid: vygl.python.bottle.response-reflected-xss
    return template("<i>" + last + "</i>")


@route("/safe")
def safe():
    name = request.query.get("name")
    # ok: vygl.python.bottle.response-reflected-xss
    return template("<h1>Hello {{name}}</h1>", name=html.escape(name))


@route("/hello")
def hello_template_variable():
    # The template is chosen by the application; the request value is a
    # template variable, which SimpleTemplate HTML-escapes when it renders it.
    name = request.query.get("name")
    # ok: vygl.python.bottle.response-reflected-xss
    return template(pick_page_template(), name=name)
