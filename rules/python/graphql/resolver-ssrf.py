# A function that only follows the resolve_* naming convention, in code that
# has not imported a GraphQL library, is not a resolver.
def resolve_gateway_url(cfg, info, stored):
    # ok: vygl.python.graphql.resolver-ssrf
    return requests.get(stored).text


# The schema base class is re-exported by a project module: still a resolver, even
# though no GraphQL library is imported directly here.
class LocalBaseQuery(schema_base.ObjectType):
    def resolve_lookup(self, info, url):
        # ruleid: vygl.python.graphql.resolver-ssrf
        return requests.get(url).text


import urllib.request

import feedparser
import httpx
import requests
import strawberry


class Query:
    def resolve_preview(self, info, url):
        # ruleid: vygl.python.graphql.resolver-ssrf
        return requests.get(url).text


def resolve_fetch(obj, info, target):
    # ruleid: vygl.python.graphql.resolver-ssrf
    return urllib.request.urlopen(target).read()


class ImportRemote:
    def mutate(self, info, src):
        # ruleid: vygl.python.graphql.resolver-ssrf
        return httpx.get(src)


def resolve_callback(obj, info):
    hook = info.variable_values["webhook"]
    # ruleid: vygl.python.graphql.resolver-ssrf
    requests.post(hook, json={"ok": True})


@strawberry.type
class StrawQuery:
    @strawberry.field
    def proxy(self, link: str) -> str:
        # ruleid: vygl.python.graphql.resolver-ssrf
        return requests.get(link).text


def resolve_delete(obj, info, url):
    # ruleid: vygl.python.graphql.resolver-ssrf
    return requests.delete(url).text


def resolve_feed(obj, info, url):
    # ruleid: vygl.python.graphql.resolver-ssrf
    return feedparser.parse(url)


def resolve_client(obj, info, url):
    client = httpx.Client()
    # ruleid: vygl.python.graphql.resolver-ssrf
    return client.post(url).text


class SafeQuery:
    def resolve_status(self, info):
        # ok: vygl.python.graphql.resolver-ssrf
        return requests.get("https://api.internal.example.com/health").text


def fetch_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter). `kwargs` is not a
    # resolver argument, so its value is not sourced and this out-of-scope fetch
    # is not flagged by THIS rule.
    url = kwargs.get("url")
    # ok: vygl.python.graphql.resolver-ssrf
    return requests.get(url).text
