from django.http import HttpResponse


def set_pref(request):
    pref = request.GET.get("theme")
    # ruleid: vygl.python.trustbound.django-session-write
    request.session["theme"] = pref
    return HttpResponse("ok")


def set_role(request):
    role = request.POST["role"]
    # ruleid: vygl.python.trustbound.django-session-write
    request.session["role"] = role
    return HttpResponse("ok")


def update_session(request):
    body = request.POST.get("blob")
    # ruleid: vygl.python.trustbound.django-session-write
    request.session.update({"blob": body})
    return HttpResponse("ok")


def setdefault_session(request):
    tz = request.GET.get("tz")
    # ruleid: vygl.python.trustbound.django-session-write
    request.session.setdefault("tz", tz)
    return HttpResponse("ok")


def from_cookie(request):
    tid = request.COOKIES.get("tid")
    # ruleid: vygl.python.trustbound.django-session-write
    request.session["tid"] = tid
    return HttpResponse("ok")


class ProfileView:
    def post(self, request):
        nick = self.request.POST.get("nick")
        # ruleid: vygl.python.trustbound.django-session-write
        self.request.session["nick"] = nick
        return HttpResponse("ok")


def safe_validated(request, form):
    # cleaned_data has passed form validation across the boundary — safe.
    if form.is_valid():
        # ok: vygl.python.trustbound.django-session-write
        request.session["theme"] = form.cleaned_data["theme"]
    return HttpResponse("ok")


def safe_derived(request):
    # Server-derived authenticated identity, not request data — safe.
    # ok: vygl.python.trustbound.django-session-write
    request.session["uid"] = request.user.id
    return HttpResponse("ok")
