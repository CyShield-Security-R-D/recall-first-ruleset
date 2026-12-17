from aiohttp import web

app = web.Application()


def setup_routes_followsymlinks():
    # ruleid: vygl.python.aiohttp.static-follow-symlinks
    app.add_static("/static", "/var/www/static", follow_symlinks=True)


def setup_routes_router():
    # ruleid: vygl.python.aiohttp.static-follow-symlinks
    app.router.add_static("/files", "/srv/files", follow_symlinks=True)


def setup_routes_webstatic():
    # ruleid: vygl.python.aiohttp.static-follow-symlinks
    routes = [web.static("/assets", "/srv/assets", follow_symlinks=True)]
    app.add_routes(routes)


def setup_routes_showindex():
    # ruleid: vygl.python.aiohttp.static-follow-symlinks
    app.router.add_static("/dl", "/srv/dl", show_index=True)


def setup_routes_safe():
    # ok: vygl.python.aiohttp.static-follow-symlinks
    app.add_static("/static", "/var/www/static")


def setup_routes_explicit_default():
    # Mitigation named by the rule message: leave follow_symlinks at its
    # default (False) and keep directory listing off.
    # ok: vygl.python.aiohttp.static-follow-symlinks
    app.router.add_static("/files", "/srv/files", follow_symlinks=False, show_index=False)
