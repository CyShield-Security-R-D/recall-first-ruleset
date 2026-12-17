import requests
import httpx
import feedparser
import urllib3
import urllib.request
from urllib.parse import urlparse

ALLOWED_HOSTS = {"api.example.com"}


def fetch_url(request):
    url = request.GET.get("url")
    # ruleid: vygl.python.django.ssrf-requests
    resp = requests.get(url)
    return resp.text


def proxy(request):
    target = request.POST["target"]
    # ruleid: vygl.python.django.ssrf-requests
    return requests.post(target, data={})


def fetch_httpx(request):
    url = request.data.get("url")
    # ruleid: vygl.python.django.ssrf-requests
    return httpx.get(url)


def webhook(request):
    hook = request.POST.get("webhook")
    # ruleid: vygl.python.django.ssrf-requests
    return httpx.Client().post(hook, json={})


def parse_feed(request):
    feed = request.GET.get("feed")
    # ruleid: vygl.python.django.ssrf-requests
    return feedparser.parse(feed)


def fetch_options(request):
    url = request.GET.get("url")
    # ruleid: vygl.python.django.ssrf-requests
    return requests.options(url)


def fetch_session_send(request):
    url = request.GET.get("url")
    s = requests.Session()
    # ruleid: vygl.python.django.ssrf-requests
    return s.get(url)


def fetch_urllib3_module(request):
    url = request.GET.get("url")
    # ruleid: vygl.python.django.ssrf-requests
    return urllib3.request("GET", url)


def fetch_urllib_retrieve(request):
    url = request.GET.get("url")
    # ruleid: vygl.python.django.ssrf-requests
    return urllib.request.urlretrieve(url, "/tmp/out")


def fetch_safe(request):
    url = request.GET.get("url")
    if urlparse(url).hostname in ALLOWED_HOSTS:
        # ok: vygl.python.django.ssrf-requests
        return requests.get("https://api.example.com/status").text
    return ""
