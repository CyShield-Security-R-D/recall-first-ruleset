import tornado.template
import tornado.web


class RenderHandler(tornado.web.RequestHandler):
    def get(self):
        tpl = self.get_argument("template")
        # ruleid: vygl.python.tornado.ssti-template-string
        t = tornado.template.Template(tpl)
        self.write(t.generate())

    def post(self):
        body = self.get_body_argument("body")
        # ruleid: vygl.python.tornado.ssti-template-string
        t = tornado.template.Template("<div>" + body + "</div>")
        self.write(t.generate())


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("name")
        # ok: vygl.python.tornado.ssti-template-string
        t = tornado.template.Template("<h1>Hello {{ name }}</h1>")
        self.write(t.generate(name=name))
