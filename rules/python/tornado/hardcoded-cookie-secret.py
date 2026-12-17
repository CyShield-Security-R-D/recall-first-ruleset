import os

import tornado.web


def make_app():
    # ruleid: vygl.python.tornado.hardcoded-cookie-secret
    return tornado.web.Application([(r"/", None)], cookie_secret="s3cr3t-do-not-share")


def make_app_2():
    # ruleid: vygl.python.tornado.hardcoded-cookie-secret
    return tornado.web.Application([(r"/", None)], cookie_secret="abcdef0123456789")


def safe_app():
    # ok: vygl.python.tornado.hardcoded-cookie-secret
    return tornado.web.Application([(r"/", None)], cookie_secret=os.environ["COOKIE_SECRET"])
