import tornado.web


class SearchHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("name")
        cur = self.application.db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.execute("SELECT * FROM users WHERE name = '" + name + "'")

    def post(self):
        uid = self.get_body_argument("id")
        cur = self.application.db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.execute(f"DELETE FROM users WHERE id = {uid}")


class CookieHandler(tornado.web.RequestHandler):
    def get(self):
        token = self.get_cookie("session")
        cur = self.application.db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.execute("SELECT * FROM sessions WHERE t = '%s'" % token)


class PathHandler(tornado.web.RequestHandler):
    def get(self):
        slug = self.path_args[0]
        cur = self.application.db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.executemany("UPDATE p SET s = '" + slug + "' WHERE id = ?", rows)


class ScriptHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("name")
        cur = self.application.db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.executescript(f"DROP TABLE {name}")


class ProcHandler(tornado.web.RequestHandler):
    def get(self):
        p = self.get_argument("proc")
        cur = self.application.db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.callproc("sp_" + p, [])


class AsyncpgHandler(tornado.web.RequestHandler):
    async def get(self):
        name = self.get_argument("name")
        conn = self.application.pg
        # ruleid: vygl.python.tornado.sql-injection
        await conn.fetch("SELECT * FROM users WHERE name = '" + name + "'")
        # ruleid: vygl.python.tornado.sql-injection
        await conn.fetchrow(f"SELECT * FROM users WHERE name = '{name}'")
        # ruleid: vygl.python.tornado.sql-injection
        await conn.fetchval("SELECT id FROM users WHERE name = '%s'" % name)


class SafeHandler(tornado.web.RequestHandler):
    def get(self):
        name = self.get_argument("name")
        cur = self.application.db.cursor()
        # ok: vygl.python.tornado.sql-injection
        cur.execute("SELECT * FROM users WHERE name = %s", (name,))


# URL regex captures arrive as parameters of the HTTP-verb methods.
class CapturedPathHandler(tornado.web.RequestHandler):
    def get(self, path):
        # ruleid: vygl.python.tornado.sql-injection
        self.application.db.cursor().execute("SELECT * FROM users WHERE name = '" + path + "'")

    def render_message(self, path):
        # Not an HTTP-verb method: the parameter is not a URL capture.
        # ok: vygl.python.tornado.sql-injection
        self.application.db.cursor().execute("SELECT * FROM users WHERE name = '" + path + "'")


class NotARequestHandler(object):
    def get(self, path):
        # ok: vygl.python.tornado.sql-injection
        self.application.db.cursor().execute("SELECT * FROM users WHERE name = '" + path + "'")


class BoundParameterHandler(tornado.web.RequestHandler):
    def get(self):
        # The statement text is built without request data; the request value
        # is passed as a bound parameter.
        name = self.get_argument("name")
        cur = self.application.db.cursor()
        stmt = load_statement("users_by_name")
        # ok: vygl.python.tornado.sql-injection
        cur.execute(stmt, (name,))
