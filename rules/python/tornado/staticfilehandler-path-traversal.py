import os
import pathlib
import shutil

import tornado.web


class DownloadHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        with open("/var/data/" + name) as f:
            self.write(f.read())


class AssetHandler(tornado.web.StaticFileHandler):
    def get(self, path):
        slug = self.path_args[0]
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        data = open(os.path.join("/srv/assets", slug)).read()
        self.write(data)


class ReadHandler(tornado.web.RequestHandler):
    def get(self):
        target = self.get_query_argument("path")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        content = pathlib.Path(target).read_text()
        self.write(content)


class WriteHandler(tornado.web.RequestHandler):
    def post(self):
        name = self.get_body_argument("dest")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        pathlib.Path(os.path.join("/var/data", name)).write_bytes(b"x")


class RemoveHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        os.remove(os.path.join("/var/data", name))


class CookieHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_cookie("last")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        shutil.copy(name, "/tmp/out")


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # ok: vygl.python.tornado.staticfilehandler-path-traversal
        with open(os.path.join("/var/data", os.path.basename(name))) as f:
            self.write(f.read())
