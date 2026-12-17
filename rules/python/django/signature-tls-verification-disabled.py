import jwt
import requests
import ssl


def decode_token(token):
    # ruleid: vygl.python.django.signature-tls-verification-disabled
    return jwt.decode(token, "secret", verify=False)


def decode_token_options(token):
    # ruleid: vygl.python.django.signature-tls-verification-disabled
    return jwt.decode(token, "secret", options={"verify_signature": False})


def fetch_insecure(url):
    # ruleid: vygl.python.django.signature-tls-verification-disabled
    return requests.get(url, verify=False)


def unverified_ctx():
    # ruleid: vygl.python.django.signature-tls-verification-disabled
    return ssl._create_unverified_context()


def decode_token_safe(token):
    # ok: vygl.python.django.signature-tls-verification-disabled
    return jwt.decode(token, "secret", algorithms=["HS256"])


def fetch_secure(url):
    # ok: vygl.python.django.signature-tls-verification-disabled
    return requests.get(url, verify=True)
