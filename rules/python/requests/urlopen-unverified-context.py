import ssl
import urllib.request


def fetch_unverified_inline():
    # ruleid: vygl.python.requests.urlopen-unverified-context
    return urllib.request.urlopen(
        "https://api.example.com", context=ssl._create_unverified_context()
    ).read()


def fetch_unverified_var():
    ctx = ssl._create_unverified_context()
    # ruleid: vygl.python.requests.urlopen-unverified-context
    return urllib.request.urlopen("https://api.example.com", context=ctx).read()


def fetch_cert_none():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    # ruleid: vygl.python.requests.urlopen-unverified-context
    return urllib.request.urlopen("https://api.example.com", context=ctx).read()


def fetch_verified():
    ctx = ssl.create_default_context()
    # ok: vygl.python.requests.urlopen-unverified-context
    return urllib.request.urlopen("https://api.example.com", context=ctx).read()
