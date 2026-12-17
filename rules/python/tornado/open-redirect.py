import tornado.web


class LoginHandler(tornado.web.RequestHandler):
    def get(self):
        nxt = self.get_argument("next")
        # ruleid: vygl.python.tornado.open-redirect
        self.redirect(nxt)


class OutHandler(tornado.web.RequestHandler):
    def get(self):
        url = self.get_query_argument("url")
        # ruleid: vygl.python.tornado.open-redirect
        self.redirect(url, permanent=True)


class BackHandler(tornado.web.RequestHandler):
    def get(self):
        ref = self.request.headers.get("Referer")
        # ruleid: vygl.python.tornado.open-redirect
        self.redirect(ref)


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        # ok: vygl.python.tornado.open-redirect
        self.redirect("/dashboard")
