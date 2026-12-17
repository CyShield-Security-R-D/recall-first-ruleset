# A function that only follows the resolve_* naming convention, in code that
# has not imported a GraphQL library, is not a resolver.
def resolve_gateway_url(cfg, info, stored):
    # ok: vygl.python.graphql.resolver-sql-injection
    get_cursor().execute(f"SELECT * FROM users WHERE name = '{stored}'")


# The schema base class is re-exported by a project module: still a resolver, even
# though no GraphQL library is imported directly here.
class LocalBaseQuery(schema_base.ObjectType):
    def resolve_lookup(self, info, url):
        # ruleid: vygl.python.graphql.resolver-sql-injection
        get_cursor().execute(f"SELECT * FROM users WHERE name = '{url}'")


import strawberry
from sqlalchemy import text


class Query:
    # graphene-style resolver: tainted arg into f-string execute
    def resolve_user(self, info, username):
        cur = get_cursor()
        # ruleid: vygl.python.graphql.resolver-sql-injection
        cur.execute(f"SELECT * FROM users WHERE name = '{username}'")
        return cur.fetchone()


class CreateUser:
    # graphene mutation: tainted arg into % formatting
    def mutate(self, info, email):
        cur = get_cursor()
        # ruleid: vygl.python.graphql.resolver-sql-injection
        cur.execute("INSERT INTO users (email) VALUES ('%s')" % email)


def resolve_search(obj, info, term):
    # ariadne-style resolver (obj, info, ...args)
    session = get_session()
    # ruleid: vygl.python.graphql.resolver-sql-injection
    session.execute(text("SELECT * FROM docs WHERE body LIKE '%" + term + "%'"))


def resolve_kwargs(obj, info, **kwargs):
    cur = get_cursor()
    name = kwargs["name"]
    # ruleid: vygl.python.graphql.resolver-sql-injection
    cur.execute("SELECT * FROM t WHERE n = '{}'".format(name))


def resolve_variable_values(obj, info):
    role = info.variable_values["role"]
    # ruleid: vygl.python.graphql.resolver-sql-injection
    User.objects.raw("SELECT * FROM users WHERE role = '" + role + "'")


@strawberry.type
class StrawberryQuery:
    @strawberry.field
    def lookup(self, code) -> str:
        cur = get_cursor()
        # ruleid: vygl.python.graphql.resolver-sql-injection
        cur.execute("SELECT * FROM items WHERE code = '%s'" % code)
        return "x"


def resolve_async(obj, info, name):
    conn = get_pg()
    # ruleid: vygl.python.graphql.resolver-sql-injection
    conn.fetch("SELECT * FROM users WHERE name = '" + name + "'")
    # ruleid: vygl.python.graphql.resolver-sql-injection
    conn.fetchrow(f"SELECT * FROM users WHERE name = '{name}'", )


def resolve_driver(obj, info, tbl):
    conn = get_engine()
    # ruleid: vygl.python.graphql.resolver-sql-injection
    conn.exec_driver_sql(f"SELECT * FROM {tbl}")


def resolve_script(obj, info, name):
    cur = get_cursor()
    # ruleid: vygl.python.graphql.resolver-sql-injection
    cur.executescript("DROP TABLE " + name)


def resolve_text(obj, info, frag):
    # ruleid: vygl.python.graphql.resolver-sql-injection
    return text("SELECT * FROM t WHERE x = " + frag)


class SafeQuery:
    def resolve_user(self, info, username):
        cur = get_cursor()
        # ok: vygl.python.graphql.resolver-sql-injection
        cur.execute("SELECT * FROM users WHERE name = %s", (username,))
        return cur.fetchone()


def query_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter); anchored kwargs
    # sourcing means this out-of-scope call is not flagged by THIS rule.
    cur = get_cursor()
    name = kwargs.get("name")
    # ok: vygl.python.graphql.resolver-sql-injection
    cur.execute("SELECT * FROM t WHERE n = '" + name + "'")
