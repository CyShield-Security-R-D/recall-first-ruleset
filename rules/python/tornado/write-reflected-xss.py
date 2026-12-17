import tornado.escape
import tornado.web


class GreetHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("name")
        # ruleid: vygl.python.tornado.write-reflected-xss
        self.write("<h1>Hello " + name + "</h1>")


class EchoHandler(tornado.web.RequestHandler):
    def post(self):
        msg = self.get_body_argument("msg")
        # ruleid: vygl.python.tornado.write-reflected-xss
        self.finish(f"<p>{msg}</p>")


class CookieHandler(tornado.web.RequestHandler):
    def get(self):
        last = self.get_cookie("last_search")
        # ruleid: vygl.python.tornado.write-reflected-xss
        self.write("You searched: " + last)


class UriHandler(tornado.web.RequestHandler):
    def get(self):
        # ruleid: vygl.python.tornado.write-reflected-xss
        self.write("<p>" + self.request.uri + "</p>")


class HeaderHandler(tornado.web.RequestHandler):
    def get(self):
        ref = self.request.headers.get("Referer")
        # ruleid: vygl.python.tornado.write-reflected-xss
        self.finish(f"<div>{ref}</div>")


class RenderStringHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_query_argument("name")
        # ruleid: vygl.python.tornado.write-reflected-xss
        self.write(self.render_string("tpl.html", greeting=name))


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("name")
        # ok: vygl.python.tornado.write-reflected-xss
        self.write("<h1>Hello " + tornado.escape.xhtml_escape(name) + "</h1>")
