import httpx
import requests

CA_BUNDLE = "/etc/ssl/certs/internal-ca.pem"


def fetch_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return requests.get("https://api.example.com", verify=False, timeout=10)


def post_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return requests.post("https://api.example.com", json={"x": 1}, verify=False, timeout=10)


def delete_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return requests.delete("https://api.example.com/x", verify=False, timeout=10)


def options_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return requests.options("https://api.example.com", verify=False, timeout=10)


def session_insecure():
    session = requests.Session()
    # ruleid: vygl.python.requests.tls-verification-disabled
    return session.put("https://api.example.com", verify=False, timeout=10)


def httpx_client_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return httpx.Client(verify=False)


def httpx_async_client_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return httpx.AsyncClient(verify=False)


def httpx_stream_insecure():
    # ruleid: vygl.python.requests.tls-verification-disabled
    return httpx.stream("GET", "https://api.example.com", verify=False)


def httpx_client_method_insecure():
    client = httpx.Client()
    # ruleid: vygl.python.requests.tls-verification-disabled
    return client.delete("https://api.example.com/x", verify=False)


def fetch_secure():
    # ok: vygl.python.requests.tls-verification-disabled
    return requests.get("https://api.example.com", verify=True, timeout=10)


def fetch_pinned():
    # ok: vygl.python.requests.tls-verification-disabled
    return requests.get("https://api.example.com", verify=CA_BUNDLE, timeout=10)
