import ldap
from fastapi import FastAPI, Request
from ldap3.utils.conv import escape_filter_chars

app = FastAPI()


def get_conn():
    ...


@app.get("/lookup")
async def lookup(username: str):
    conn = get_conn()
    # ruleid: vygl.python.fastapi.ldap-injection
    return conn.search_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, f"(uid={username})")


@app.get("/find")
async def find(request: Request):
    name = request.query_params["name"]
    conn = get_conn()
    # ruleid: vygl.python.fastapi.ldap-injection
    return conn.search("dc=example,dc=com", "(cn=" + name + ")")


@app.get("/auth")
async def auth(user: str):
    conn = get_conn()
    # ruleid: vygl.python.fastapi.ldap-injection
    return conn.search(search_filter="(sAMAccountName=%s)" % user)


@app.get("/safe-lookup")
async def safe_lookup(username: str):
    conn = get_conn()
    safe = escape_filter_chars(username)
    # ok: vygl.python.fastapi.ldap-injection
    return conn.search_s("dc=example,dc=com", ldap.SCOPE_SUBTREE, f"(uid={safe})")
