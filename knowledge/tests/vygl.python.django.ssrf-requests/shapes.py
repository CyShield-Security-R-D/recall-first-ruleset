# Semantic tests for vygl.python.django.ssrf-requests (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import requests
from django.http import HttpResponse, HttpResponseBadRequest
from django.utils.http import url_has_allowed_host_and_scheme
from django.views import View


def proxy(request):
    # ruleid: vygl.python.django.ssrf-requests
    return HttpResponse(requests.get(request.GET.get("url")).content)


def post_hook(request):
    target = request.POST["hook"]
    with requests.Session() as s:
        # ruleid: vygl.python.django.ssrf-requests
        return HttpResponse(s.post(target, data=b"ping").status_code)


class Fetch(View):
    def get(self, request):
        # ruleid: vygl.python.django.ssrf-requests
        return HttpResponse(requests.get(self.request.GET.get("u")).text)


def checked(request):
    url = request.GET.get("next", "")
    if not url_has_allowed_host_and_scheme(url, allowed_hosts={"example.org"}):
        return HttpResponseBadRequest()
    # todook: vygl.python.django.ssrf-requests
    return HttpResponse(requests.get(url).text)


def search(request):
    # todook: vygl.python.django.ssrf-requests
    r = requests.post("https://search.example.org/api", json={"q": request.GET.get("q")})
    return HttpResponse(r.text)


def by_route(request, host):
    # todoruleid: vygl.python.django.ssrf-requests
    return HttpResponse(requests.get("http://" + host + "/status").text)


def health(request):
    # ok: vygl.python.django.ssrf-requests
    return HttpResponse(requests.get("https://example.org/health").text)
