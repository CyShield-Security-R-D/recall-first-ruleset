import ssl

import httpx
import requests


def client_no_hostname_check():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    # ruleid: vygl.python.requests.httpx-client-insecure-context
    return httpx.Client(verify=ctx)


def async_client_cert_none():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.verify_mode = ssl.CERT_NONE
    # ruleid: vygl.python.requests.httpx-client-insecure-context
    return httpx.AsyncClient(verify=ctx)


def default_context_downgraded():
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    # ruleid: vygl.python.requests.httpx-client-insecure-context
    return httpx.Client(verify=ctx)


def session_insecure_context():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.verify_mode = ssl.CERT_NONE
    session = requests.Session()
    # ruleid: vygl.python.requests.httpx-client-insecure-context
    session.verify = ctx
    return session


def client_secure_context():
    ctx = ssl.create_default_context(cafile="/etc/ssl/certs/internal-ca.pem")
    # ok: vygl.python.requests.httpx-client-insecure-context
    return httpx.Client(verify=ctx)
