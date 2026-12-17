import requests

CA_BUNDLE = "/etc/ssl/certs/internal-ca.pem"


def build_insecure_session():
    session = requests.Session()
    # ruleid: vygl.python.requests.session-verify-disabled
    session.verify = False
    return session


def build_secure_session():
    session = requests.Session()
    # ok: vygl.python.requests.session-verify-disabled
    session.verify = CA_BUNDLE
    return session


def build_default_session():
    session = requests.Session()
    # ok: vygl.python.requests.session-verify-disabled
    session.verify = True
    return session
