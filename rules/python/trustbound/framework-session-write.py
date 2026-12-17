import cherrypy
import tornado.web
from aiohttp_session import get_session


# --- Pyramid ---
def pyramid_view(request):
    theme = request.params.get("theme")
    # ruleid: vygl.python.trustbound.framework-session-write
    request.session["theme"] = theme
    return {}


def pyramid_matchdict(request):
    tenant = request.matchdict["tenant"]
    # ruleid: vygl.python.trustbound.framework-session-write
    request.session.update({"tenant": tenant})
    return {}


# --- aiohttp_session ---
async def aiohttp_handler(request):
    session = await get_session(request)
    nick = request.query.get("nick")
    # ruleid: vygl.python.trustbound.framework-session-write
    session["nick"] = nick
    return None


async def aiohttp_json(request):
    session = await get_session(request)
    body = await request.json()
    # ruleid: vygl.python.trustbound.framework-session-write
    session.update(body)
    return None


# --- Tornado ---
class TornadoHandler(tornado.web.RequestHandler):
    def post(self):
        uid = self.get_argument("uid")
        # ruleid: vygl.python.trustbound.framework-session-write
        self.set_secure_cookie("uid", uid)

    def put(self):
        role = self.get_body_argument("role")
        # ruleid: vygl.python.trustbound.framework-session-write
        self.session["role"] = role


# --- CherryPy ---
class CherryRoot:
    @cherrypy.expose
    def index(self, **kwargs):
        lang = cherrypy.request.params.get("lang")
        # ruleid: vygl.python.trustbound.framework-session-write
        cherrypy.session["lang"] = lang
        return "ok"


# --- web2py ---
def web2py_action():
    from gluon import current

    session = current.session
    request = current.request
    color = request.vars["color"]
    # ruleid: vygl.python.trustbound.framework-session-write
    session["color"] = color


# --- safe ---
def safe_read(request):
    # Reading from the session is not a sink.
    current = request.session.get("theme")
    # ok: vygl.python.trustbound.framework-session-write
    request.session["echo"] = "constant-value"
    return current
