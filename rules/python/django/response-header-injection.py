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


def build_audit_record(request, errors):
    # Subscript assignment on a plain dict is not a response header write.
    extra = {}
    # ok: vygl.python.django.response-header-injection
    extra["failure_reason"] = request.POST.get("reason")
    field = request.GET.get("field")
    # ok: vygl.python.django.response-header-injection
    errors[field] = "invalid"
    return extra


def set_custom_header(request):
    resp = HttpResponse()
    # ruleid: vygl.python.django.response-header-injection
    resp["X-Trace"] = request.headers.get("X-Trace")
    return resp


def set_custom_header_on_param(request, response):
    # ruleid: vygl.python.django.response-header-injection
    response.headers["X-Tenant"] = request.GET.get("tenant")
    return response


def set_cookie_constant_value(request):
    resp = HttpResponse()
    lifetime = int(request.GET.get("ttl", "60"))
    # ok: vygl.python.django.response-header-injection
    resp.set_cookie("seen", "1", max_age=lifetime, secure=request.is_secure())
    return resp


def set_header_with_request_chosen_name(request):
    resp = HttpResponse()
    # ruleid: vygl.python.django.response-header-injection
    resp[request.GET.get("header")] = "1"
    return resp


def set_header_on_response_from_factory(request, get_response):
    r = get_response(request)
    # ruleid: vygl.python.django.response-header-injection
    r["X-Trace"] = request.GET.get("trace")
    return r


def record_in_result_of_other_call(request):
    stats = collect_stats(request)
    # ok: vygl.python.django.response-header-injection
    stats["label"] = request.GET.get("label")
    return stats


class TracedView(View):
    def dispatch(self, request, *args, **kwargs):
        res = super().dispatch(request, *args, **kwargs)
        # ruleid: vygl.python.django.response-header-injection
        res["X-Trace"] = request.GET.get("trace")
        return res

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        # A context dict from the parent class is not a response.
        # ok: vygl.python.django.response-header-injection
        ctx["query"] = self.request.GET.get("q")
        return ctx
