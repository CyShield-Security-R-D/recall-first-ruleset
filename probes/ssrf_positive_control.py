"""Positive control for the SSRF receiver-binding rules.

Every `ruleid:` line is a shape the rule MUST still catch after binding.
Every `ok:` line is a shape the binding is supposed to exclude.
"""
import os

import httpx
import requests


# --- MUST FIRE: client on self, assigned in __init__, used in another method.
#     This is a shape seen in production code during the study (client stored on self).
class Gateway:
    def __init__(self, session=None, insecure=False):
        self.http = session or httpx.AsyncClient(verify=not insecure)

    async def fetch(self, request):
        url = request.args.get("url")
        # ruleid: vygl.python.requests.ssrf-user-url
        return await self.http.get(url)

    async def forward(self, request, method):
        url = request.args.get("target")
        # ruleid: vygl.python.requests.ssrf-user-url
        return await self.http.request(method, url)


# --- MUST FIRE: plain self-attribute assignment, no `or`
class SimpleClient:
    def __init__(self):
        self.session = requests.Session()

    def go(self, request):
        target = request.args.get("t")
        # ruleid: vygl.python.requests.ssrf-user-url
        return self.session.get(target)


# --- MUST FIRE: local variable bound to a constructor
def local_client(request):
    u = request.args.get("u")
    c = httpx.Client()
    # ruleid: vygl.python.requests.ssrf-user-url
    return c.get(u)


# --- MUST FIRE: module-qualified call
def module_level(request):
    u = request.args.get("u")
    # ruleid: vygl.python.requests.ssrf-user-url
    return requests.get(u)


# --- MUST NOT FIRE: a dict on self is not an HTTP client
class Cache:
    def __init__(self):
        self._cache = {}

    def lookup(self, request):
        k = request.args.get("k")
        # ok: vygl.python.requests.ssrf-user-url
        return self._cache.get(k)


# --- MUST NOT FIRE: environment read
def env_read():
    # ok: vygl.python.requests.ssrf-user-url
    return os.environ.get("SOME_URL")


# --- MUST NOT FIRE: ORM session lookup
def orm_lookup(session, request, Model):
    pk = request.args.get("id")
    # ok: vygl.python.requests.ssrf-user-url
    return session.get(Model, pk)
