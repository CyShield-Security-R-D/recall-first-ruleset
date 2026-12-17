# Semantic tests for vygl.python.tornado.sql-injection (spec revision 1).
# ruleid/ok: every engine; ruleid(<engine>)/ok(<engine>): one engine;
# todoruleid: documented false negative; todook: documented false positive.
import sqlite3

import tornado.web

db = sqlite3.connect(":memory:")


class SearchHandler(tornado.web.RequestHandler):
    def get(self):
        q = self.get_argument("q")
        cur = db.cursor()
        # ruleid: vygl.python.tornado.sql-injection
        cur.execute("SELECT * FROM items WHERE name = '%s'" % q)
        self.write({"rows": cur.fetchall()})


class AsyncHandler(tornado.web.RequestHandler):
    async def post(self):
        name = self.get_body_argument("name")
        # ruleid: vygl.python.tornado.sql-injection
        db.execute(f"INSERT INTO items (name) VALUES ('{name}')")


class CookieHandler(tornado.web.RequestHandler):
    def get(self):
        # ruleid: vygl.python.tornado.sql-injection
        db.execute("SELECT * FROM sessions WHERE token = '" + self.get_cookie("sid") + "'")


class ParamHandler(tornado.web.RequestHandler):
    def get(self):
        # ok: vygl.python.tornado.sql-injection
        db.execute("SELECT * FROM items WHERE name = ?", (self.get_argument("q"),))


class NumericHandler(tornado.web.RequestHandler):
    def get(self):
        item_id = int(self.get_argument("id"))
        # todook: vygl.python.tornado.sql-injection
        db.execute("SELECT * FROM items WHERE id = " + str(item_id))


class PathArgHandler(tornado.web.RequestHandler):
    def get(self, slug):
        # todoruleid: vygl.python.tornado.sql-injection
        db.execute("SELECT * FROM items WHERE slug = '%s'" % slug)


class HealthHandler(tornado.web.RequestHandler):
    def get(self):
        # ok: vygl.python.tornado.sql-injection
        db.execute("SELECT 1")
