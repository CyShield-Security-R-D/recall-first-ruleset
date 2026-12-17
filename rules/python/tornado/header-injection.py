import tornado.escape
import tornado.web


class TypeHandler(tornado.web.RequestHandler):
    def get(self):
        ctype = self.get_argument("type")
        # ruleid: vygl.python.tornado.header-injection
        self.set_header("Content-Type", ctype)


class TrackHandler(tornado.web.RequestHandler):
    def get(self):
        ref = self.get_query_argument("ref")
        # ruleid: vygl.python.tornado.header-injection
        self.add_header("X-Ref", ref)


class PrefHandler(tornado.web.RequestHandler):
    def post(self):
        lang = self.get_body_argument("lang")
        # ruleid: vygl.python.tornado.header-injection
        self.set_cookie("lang", lang)


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        # ok: vygl.python.tornado.header-injection
        self.set_header("Content-Type", "application/json")
