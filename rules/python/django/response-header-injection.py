from django.http import HttpResponse
from django.utils.http import url_has_allowed_host_and_scheme


def set_location(request):
    target = request.GET.get("next")
    resp = HttpResponse()
    # ruleid: vygl.python.django.response-header-injection
    resp["Location"] = target
    return resp


def set_disposition(request):
    fname = request.GET.get("filename")
    resp = HttpResponse()
    # ruleid: vygl.python.django.response-header-injection
    resp["Content-Disposition"] = "attachment; filename=" + fname
    return resp


def set_cookie_val(request):
    pref = request.POST.get("pref")
    resp = HttpResponse()
    # ruleid: vygl.python.django.response-header-injection
    resp.set_cookie("pref", pref)
    return resp


def set_location_safe(request):
    target = request.GET.get("next")
    if not url_has_allowed_host_and_scheme(target, allowed_hosts={request.get_host()}):
        target = "/"
    resp = HttpResponse()
    # ok: vygl.python.django.response-header-injection
    resp["Location"] = target
    return resp
