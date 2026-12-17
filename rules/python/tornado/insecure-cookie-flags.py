import tornado.web


class SessionHandler(tornado.web.RequestHandler):
    def post(self):
        # ruleid: vygl.python.tornado.insecure-cookie-flags
        self.set_cookie("session", "abc123", secure=False)


class TokenHandler(tornado.web.RequestHandler):
    def post(self):
        # ruleid: vygl.python.tornado.insecure-cookie-flags
        self.set_cookie("token", "xyz", httponly=False)


class SecureSessionHandler(tornado.web.RequestHandler):
    def post(self):
        # ruleid: vygl.python.tornado.insecure-cookie-flags
        self.set_secure_cookie("uid", "42", httponly=False)


class SafeHandler(tornado.web.RequestHandler):
    def post(self):
        # ok: vygl.python.tornado.insecure-cookie-flags
        self.set_secure_cookie("uid", "42", secure=True, httponly=True)
