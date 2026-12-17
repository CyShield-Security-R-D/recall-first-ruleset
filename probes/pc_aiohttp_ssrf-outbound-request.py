"""Positive control for the SSRF receiver-binding rules.

Every `ruleid:` line is a shape the rule MUST still catch after binding.
Every `ok:` line is a shape the binding is supposed to exclude.
A `todoruleid:` line is a shape the rule no longer catches since the precision audit
anchored sources to the framework (14fd961); the note above it says why.

aiohttp variant. The rule's sources only apply in files importing aiohttp and inside
`async def` functions; until 2026-09-23 this file imported neither and never fired on
any `ruleid:` line (checked against the rule at 6749c1b and a13e75f), so it did not
test the rule. The receiver shapes are unchanged; only the idiom was fixed.
"""
import os

import aiohttp
import httpx
import requests


# --- MUST FIRE: client on self, assigned in __init__, used in another method.
#     This is a shape seen in production code during the study (client stored on self).
class Gateway:
    def __init__(self, session=None, insecure=False):
        self.http = session or httpx.AsyncClient(verify=not insecure)

    async def fetch(self, request):
        url = request.query.get("url")
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        return await self.http.get(url)

    async def forward(self, request, method):
        url = request.query.get("target")
        # `request` here is a bare parameter; since the precision audit the rule needs a framework-anchored source.
        # todoruleid: vygl.python.aiohttp.ssrf-outbound-request
        return await self.http.request(method, url)


# --- MUST FIRE: plain self-attribute assignment, no `or`
class SimpleClient:
    def __init__(self):
        self.session = requests.Session()

    async def go(self, request):
        target = request.query.get("t")
        # ruleid: vygl.python.aiohttp.ssrf-outbound-request
        return self.session.get(target)


# --- MUST FIRE: local variable bound to a constructor
async def local_client(request):
    u = request.query.get("u")
    c = httpx.Client()
    # ruleid: vygl.python.aiohttp.ssrf-outbound-request
    return c.get(u)


# --- MUST FIRE: module-qualified call
async def module_level(request):
    u = request.query.get("u")
    # ruleid: vygl.python.aiohttp.ssrf-outbound-request
    return requests.get(u)


# --- MUST NOT FIRE: a dict on self is not an HTTP client
class Cache:
    def __init__(self):
        self._cache = {}

    def lookup(self, request):
        k = request.query.get("k")
        # ok: vygl.python.aiohttp.ssrf-outbound-request
        return self._cache.get(k)


# --- MUST NOT FIRE: environment read
def env_read():
    # ok: vygl.python.aiohttp.ssrf-outbound-request
    return os.environ.get("SOME_URL")


# --- MUST NOT FIRE: ORM session lookup
def orm_lookup(session, request, Model):
    pk = request.query.get("id")
    # ok: vygl.python.aiohttp.ssrf-outbound-request
    return session.get(Model, pk)
