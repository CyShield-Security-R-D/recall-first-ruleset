import tornado.template
import tornado.web


def make_app():
    # ruleid: vygl.python.tornado.autoescape-disabled
    return tornado.web.Application([(r"/", None)], autoescape=None)


def make_loader():
    # ruleid: vygl.python.tornado.autoescape-disabled
    return tornado.template.Loader("templates", autoescape=None)


def make_template(src):
    # ruleid: vygl.python.tornado.autoescape-disabled
    return tornado.template.Template(src, autoescape=None)


def safe_app():
    # ok: vygl.python.tornado.autoescape-disabled
    return tornado.web.Application([(r"/", None)], autoescape="xhtml_escape")


def safe_loader():
    # ok: vygl.python.tornado.autoescape-disabled
    return tornado.template.Loader("templates", autoescape="xhtml_escape")


def safe_template(src):
    # autoescape left at its default ("xhtml_escape")
    # ok: vygl.python.tornado.autoescape-disabled
    return tornado.template.Template(src)
