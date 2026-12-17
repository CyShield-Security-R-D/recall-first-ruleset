import http.client
import ssl
import urllib.request


def unverified():
    # ruleid: vygl.python.stdlib.ssl-disabled-verification
    return ssl._create_unverified_context()


def context_no_hostname():
    ctx = ssl.create_default_context()
    # ruleid: vygl.python.stdlib.ssl-disabled-verification
    ctx.check_hostname = False
    return ctx


def context_cert_none():
    ctx = ssl.create_default_context()
    # ruleid: vygl.python.stdlib.ssl-disabled-verification
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


def inline_httpsconn():
    # ruleid: vygl.python.stdlib.ssl-disabled-verification
    return http.client.HTTPSConnection("example.com", context=ssl._create_unverified_context())


def inline_urlopen(url):
    # ruleid: vygl.python.stdlib.ssl-disabled-verification
    return urllib.request.urlopen(url, context=ssl._create_unverified_context())


def secure_context():
    # ok: vygl.python.stdlib.ssl-disabled-verification
    ctx = ssl.create_default_context()
    ctx.verify_mode = ssl.CERT_REQUIRED
    return ctx
