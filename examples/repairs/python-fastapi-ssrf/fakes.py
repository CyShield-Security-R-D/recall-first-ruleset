"""A stand-in for httpx.get that records requested URLs and never touches the network."""
import contextlib
from unittest import mock

import httpx


@contextlib.contextmanager
def recording_http():
    calls = []

    def fake_get(url, *args, **kwargs):
        calls.append({"url": str(url), "follow_redirects": kwargs.get("follow_redirects")})
        return httpx.Response(200, text="<title>Example</title>",
                              request=httpx.Request("GET", str(url)))

    with mock.patch.object(httpx, "get", side_effect=fake_get):
        yield calls
