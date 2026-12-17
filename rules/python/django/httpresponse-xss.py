from django.http import (
    HttpResponse,
    HttpResponseBadRequest,
    HttpResponseForbidden,
    HttpResponseGone,
    HttpResponseNotFound,
    HttpResponseServerError,
    JsonResponse,
    StreamingHttpResponse,
)
from django.shortcuts import render
from django.utils.html import escape
from django.utils.safestring import SafeString, mark_safe


def echo_name(request):
    name = request.GET.get("name")
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponse("<h1>Hello " + name + "</h1>")


def echo_q(request):
    q = request.GET["q"]
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponse(f"<p>You searched for {q}</p>")


def not_found(request):
    page = request.GET.get("page")
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponseNotFound("<h1>No such page: " + page + "</h1>")


def forbidden(request):
    user = request.headers.get("X-User")
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponseForbidden("Denied for " + user)


def server_error(request):
    detail = request.POST.get("detail")
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponseServerError("<pre>" + detail + "</pre>")


def write_path(request):
    note = request.GET.get("note")
    resp = HttpResponse()
    # ruleid: vygl.python.django.httpresponse-xss
    resp.write("<div>" + note + "</div>")
    return resp


def bad_request(request):
    field = request.POST.get("field")
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponseBadRequest("<b>Invalid: " + field + "</b>")


def gone(request):
    res = request.GET["res"]
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponseGone(f"<i>{res} is gone</i>")


def streaming(request):
    chunk = request.GET.get("chunk")
    # ruleid: vygl.python.django.httpresponse-xss
    return StreamingHttpResponse("<div>" + chunk + "</div>")


def json_as_html(request):
    payload = request.GET.get("payload")
    # ruleid: vygl.python.django.httpresponse-xss
    return JsonResponse({"x": payload}, content_type="text/html", safe=False)


def mark_safe_path(request):
    bio = request.GET.get("bio")
    # ruleid: vygl.python.django.httpresponse-xss
    return mark_safe("<p>" + bio + "</p>")


def safestring_path(request):
    note = request.GET.get("note")
    # ruleid: vygl.python.django.httpresponse-xss
    return SafeString("<span>" + note + "</span>")


def writelines_path(request):
    note = request.GET.get("note")
    resp = HttpResponse()
    # ruleid: vygl.python.django.httpresponse-xss
    resp.writelines(["<div>", note, "</div>"])
    return resp


def fullpath(request):
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponse("<a>" + request.get_full_path() + "</a>")


def url_kwarg(request):
    slug = request.resolver_match.kwargs.get("slug")
    # ruleid: vygl.python.django.httpresponse-xss
    return HttpResponse("<h1>" + slug + "</h1>")


def echo_template(request):
    name = request.GET.get("name")
    # ok: vygl.python.django.httpresponse-xss
    return render(request, "greeting.html", {"name": name})


def json_api(request):
    payload = request.GET.get("payload")
    # ok: vygl.python.django.httpresponse-xss
    return JsonResponse({"x": payload})


def echo_escaped(request):
    name = request.GET.get("name")
    # ok: vygl.python.django.httpresponse-xss
    return HttpResponse("<h1>Hello " + escape(name) + "</h1>")


def theme_class(request):
    # `conf` is a settings/config object, not the request. The old rule sourced
    # `$REQ.GET.get(...)` on any receiver name; anchored to `request`/`req` it
    # does not, so this benign attribute read is not flagged.
    theme = conf.GET.get("theme")
    # ok: vygl.python.django.httpresponse-xss
    return HttpResponse("<body class='" + theme + "'>ok</body>")
