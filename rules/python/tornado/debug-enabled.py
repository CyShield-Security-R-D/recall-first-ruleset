import tornado.web


def make_app():
    # ruleid: vygl.python.tornado.debug-enabled
    return tornado.web.Application([(r"/", None)], debug=True)


def make_app_traceback():
    # ruleid: vygl.python.tornado.debug-enabled
    return tornado.web.Application([(r"/", None)], serve_traceback=True)


def make_app_autoreload():
    # ruleid: vygl.python.tornado.debug-enabled
    return tornado.web.Application([(r"/", None)], autoreload=True)


def safe_app():
    # ok: vygl.python.tornado.debug-enabled
    return tornado.web.Application([(r"/", None)], debug=False)
