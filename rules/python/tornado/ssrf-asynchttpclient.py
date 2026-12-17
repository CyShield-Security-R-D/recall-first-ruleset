import urllib.parse
import urllib.request

import httpx
import requests
import tornado.httpclient
import tornado.web
from tornado.httpclient import AsyncHTTPClient, HTTPRequest


class FetchHandler(tornado.web.RequestHandler):
    async def get(self):
        url = self.get_argument("url")
        client = AsyncHTTPClient()
        # ruleid: vygl.python.tornado.ssrf-asynchttpclient
        resp = await client.fetch(url)
        self.write(resp.body)


class ProxyHandler(tornado.web.RequestHandler):
    async def post(self):
        target = self.get_body_argument("target")
        client = AsyncHTTPClient()
        # ruleid: vygl.python.tornado.ssrf-asynchttpclient
        req = HTTPRequest(target, method="GET")
        # ruleid: vygl.python.tornado.ssrf-asynchttpclient
        await client.fetch(req)


class PreviewHandler(tornado.web.RequestHandler):
    async def get(self):
        link = self.get_query_argument("link")
        # ruleid: vygl.python.tornado.ssrf-asynchttpclient
        requests.get(link, timeout=5)


class HttpxHandler(tornado.web.RequestHandler):
    async def get(self):
        link = self.get_query_argument("link")
        # ruleid: vygl.python.tornado.ssrf-asynchttpclient
        httpx.post(link)


class UrllibHandler(tornado.web.RequestHandler):
    async def get(self):
        link = self.get_query_argument("link")
        # ruleid: vygl.python.tornado.ssrf-asynchttpclient
        urllib.request.urlopen(link)


class SafeHandler(tornado.web.RequestHandler):
    async def get(self):
        client = AsyncHTTPClient()
        # ok: vygl.python.tornado.ssrf-asynchttpclient
        resp = await client.fetch("https://api.internal.example.com/status")
        self.write(resp.body)


ALLOWED_HOSTS = {"api.partner.example.com"}


def validate_url(raw):
    parsed = urllib.parse.urlparse(raw)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError("blocked target")
    return raw


class GuardedFetchHandler(tornado.web.RequestHandler):
    async def get(self):
        # Mitigated: the URL is validated against a scheme/host allowlist first.
        url = validate_url(self.get_argument("url"))
        client = AsyncHTTPClient()
        # ok: vygl.python.tornado.ssrf-asynchttpclient
        resp = await client.fetch(url)
        self.write(resp.body)


class FixedUpstreamHandler(tornado.web.RequestHandler):
    async def get(self):
        # The destination comes from configuration; the request value only
        # reaches a request header.
        trace = self.get_argument("trace")
        client = AsyncHTTPClient()
        # ok: vygl.python.tornado.ssrf-asynchttpclient
        resp = await client.fetch(self.settings["upstream_url"], headers={"X-Trace": trace})
        self.write(resp.body)
