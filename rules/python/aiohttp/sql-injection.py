from aiohttp import web


async def list_users(request):
    name = request.query.get("name")
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    rows = await conn.fetch("SELECT * FROM users WHERE name = '" + name + "'")
    return web.json_response([dict(r) for r in rows])


async def get_user(request):
    uid = request.match_info["id"]
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    row = await conn.fetchrow(f"SELECT * FROM users WHERE id = {uid}")
    return web.json_response(dict(row))


async def update_user(request):
    body = await request.json()
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    await conn.execute("UPDATE users SET role = '{}'".format(body["role"]))
    return web.Response(text="ok")


async def count_user(request):
    name = request.query["name"]
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    n = await conn.fetchval("SELECT count(*) FROM users WHERE name = '" + name + "'")
    return web.json_response({"n": n})


async def script_user(request):
    name = request.headers.get("X-Name")
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    await conn.executescript(f"DROP TABLE {name}")
    return web.Response(text="ok")


async def proc_user(request):
    p = request.cookies.get("proc")
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    await conn.callproc("sp_" + p, [])
    return web.Response(text="ok")


async def fetchall_user(request):
    name = await request.text()
    conn = request.app["db"]
    # ruleid: vygl.python.aiohttp.sql-injection
    await conn.fetch_all("SELECT * FROM users WHERE name = '" + name + "'")
    return web.Response(text="ok")


async def get_user_safe(request):
    uid = request.match_info["id"]
    conn = request.app["db"]
    # ok: vygl.python.aiohttp.sql-injection
    row = await conn.fetchrow("SELECT * FROM users WHERE id = $1", uid)
    return web.json_response(dict(row))


async def lookup_with_bound_value(request):
    # The statement text is built without request data; the request value is
    # passed as a bound parameter, which the driver never interprets as SQL.
    name = request.query.get("name")
    conn = request.app["db"]
    stmt = load_statement("users_by_name")
    # ok: vygl.python.aiohttp.sql-injection
    rows = await conn.fetch(stmt, name)
    return web.json_response([dict(r) for r in rows])
