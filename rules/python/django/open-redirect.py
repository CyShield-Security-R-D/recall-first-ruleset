from django.shortcuts import redirect
from django.http import HttpResponseRedirect, HttpResponsePermanentRedirect
from django.utils.http import url_has_allowed_host_and_scheme


def login_redirect(request):
    nxt = request.GET.get("next")
    # ruleid: vygl.python.django.open-redirect
    return redirect(nxt)


def post_redirect(request):
    target = request.POST["target"]
    # ruleid: vygl.python.django.open-redirect
    return HttpResponseRedirect(target)


def referer_redirect(request):
    back = request.headers.get("Referer")
    # ruleid: vygl.python.django.open-redirect
    return HttpResponsePermanentRedirect(back)


def safe_redirect(request):
    nxt = request.GET.get("next")
    if not url_has_allowed_host_and_scheme(nxt, allowed_hosts={request.get_host()}):
        nxt = "/"
    # ok: vygl.python.django.open-redirect
    return redirect(nxt)


def static_redirect(request):
    # ok: vygl.python.django.open-redirect
    return redirect("/dashboard/")
