import tornado.web


def make_app():
    # ruleid: vygl.python.tornado.xsrf-disabled
    return tornado.web.Application([(r"/", None)], xsrf_cookies=False)


class ApiHandler(tornado.web.RequestHandler):
    # ruleid: vygl.python.tornado.xsrf-disabled
    def check_xsrf_cookie(self):
        pass

    def post(self):
        self.write("ok")


class OtherHandler(tornado.web.RequestHandler):
    # ruleid: vygl.python.tornado.xsrf-disabled
    def check_xsrf_cookie(self):
        return

    def post(self):
        self.write("ok")


def safe_app():
    # ok: vygl.python.tornado.xsrf-disabled
    return tornado.web.Application([(r"/", None)], xsrf_cookies=True)
