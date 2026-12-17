import base64

import aiohttp_session
from aiohttp import web
from aiohttp_session import SimpleCookieStorage, setup
from aiohttp_session.cookie_storage import EncryptedCookieStorage


def setup_simple(app):
    # ruleid: vygl.python.aiohttp.insecure-session-cookie-storage
    setup(app, SimpleCookieStorage())


def setup_simple_qualified(app):
    # ruleid: vygl.python.aiohttp.insecure-session-cookie-storage
    aiohttp_session.setup(app, aiohttp_session.SimpleCookieStorage())


def make_simple_storage():
    # ruleid: vygl.python.aiohttp.insecure-session-cookie-storage
    return SimpleCookieStorage(cookie_name="AIOHTTP_SESSION")


def setup_encrypted(app):
    secret = base64.urlsafe_b64decode(b"0" * 44)
    # ok: vygl.python.aiohttp.insecure-session-cookie-storage
    setup(app, EncryptedCookieStorage(secret))
