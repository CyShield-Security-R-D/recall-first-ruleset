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


class GuardedRealpathPrefixHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # Canonicalise, test against the base directory, leave on failure: the path
        # that reaches the sink is confined to the base directory.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if not full.startswith(base + os.sep):
            raise ValueError("outside the base directory")
        # ok: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(full).read())


class GuardedResolvedParentsHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        base = pathlib.Path("/srv/files")
        target = base / name
        if base not in target.resolve().parents:
            raise ValueError("outside the base directory")
        # ok: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(target).read())


class GuardedIsRelativeToHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        base = pathlib.Path("/srv/files")
        target = (base / name).resolve()
        if not target.is_relative_to(base):
            return None
        # ok: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(target).read())


class GuardedResolvedParentEqualsHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        base = pathlib.Path("/srv/files")
        target = base / name
        if target.resolve().parent != base.resolve():
            raise ValueError("outside the base directory")
        # ok: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(target).read())


class RawPrefixIsNotContainmentHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # A prefix test on the raw, un-normalised string does not confine the path
        # ("reports/../../etc/passwd" passes it).
        base = "/srv/files"
        full = os.path.join(base, name)
        if not name.startswith("reports"):
            raise ValueError("unexpected name")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(full).read())


class CheckWithoutExitIsNotAGuardHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        base = "/srv/files"
        full = os.path.join(base, name)
        if not os.path.realpath(full).startswith(base):
            print("path escapes the base directory")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(full).read())


class LexicalIsRelativeToIsNotAGuardHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        base = pathlib.Path("/srv/files")
        # is_relative_to is lexical: without resolve(), "x/../../etc" still passes.
        target = base / name
        if not target.is_relative_to(base):
            return None
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(target).read())


class DenyListIsNotContainmentHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # A test that rejects one directory (deny-list) leaves every other location
        # reachable: it is not a containment check.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if full.startswith(base + "/private"):
            raise ValueError("private area")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(full).read())


class GuardedPositiveBranchHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # The sink sits inside the branch taken only when the canonical path is
        # under the base directory.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if full.startswith(base + os.sep):
            # ok: vygl.python.tornado.staticfilehandler-path-traversal
            self.write(open(full).read())
        raise ValueError("outside the base directory")


class GuardedRealpathPrefixWeakenedHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # Containment test weakened by a second condition: unless STRICT_PATHS is set the
        # traversing path goes through.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if not full.startswith(base + os.sep) and os.environ.get("STRICT_PATHS"):
            raise ValueError("outside the base directory")
        # ruleid: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(full).read())


class GuardedRealpathPrefixOrEmptyHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("file")
        # A disjunction keeps the guarantee: every path that fails the test still leaves.
        base = "/srv/files"
        full = os.path.realpath(os.path.join(base, name))
        if not name or not full.startswith(base + os.sep):
            raise ValueError("outside the base directory")
        # ok: vygl.python.tornado.staticfilehandler-path-traversal
        self.write(open(full).read())
