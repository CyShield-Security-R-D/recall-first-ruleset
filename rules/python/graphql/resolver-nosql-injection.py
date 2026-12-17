# A function that only follows the resolve_* naming convention, in code that
# has not imported a GraphQL library, is not a resolver.
def resolve_gateway_url(cfg, info, stored):
    # ok: vygl.python.graphql.resolver-nosql-injection
    return get_db().users.find_one(stored)


# The schema base class is re-exported by a project module: still a resolver, even
# though no GraphQL library is imported directly here.
class LocalBaseQuery(schema_base.ObjectType):
    def resolve_lookup(self, info, url):
        # ruleid: vygl.python.graphql.resolver-nosql-injection
        return get_db().users.find_one(url)


import strawberry

db = get_db()


class Query:
    def resolve_user(self, info, criteria):
        # ruleid: vygl.python.graphql.resolver-nosql-injection
        return db.users.find_one(criteria)


def resolve_search(obj, info, query):
    # ruleid: vygl.python.graphql.resolver-nosql-injection
    return list(db.docs.find(query))


class DeleteAccount:
    def mutate(self, info, filt):
        # ruleid: vygl.python.graphql.resolver-nosql-injection
        db.accounts.delete_many(filt)


def resolve_where(obj, info):
    cond = info.variable_values["cond"]
    # ruleid: vygl.python.graphql.resolver-nosql-injection
    return db.items.find({"$where": "this.qty > " + cond})


@strawberry.type
class StrawQuery:
    @strawberry.field
    def lookup(self, q: dict) -> list:
        # ruleid: vygl.python.graphql.resolver-nosql-injection
        return list(db.products.find(q))


class SafeQuery:
    def resolve_user(self, info, username):
        # ok: vygl.python.graphql.resolver-nosql-injection
        return db.users.find_one({"username": str(username)})


def find_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter); anchored kwargs
    # sourcing means this out-of-scope call is not flagged by THIS rule.
    filt = kwargs.get("filter")
    # ok: vygl.python.graphql.resolver-nosql-injection
    return db.docs.find(filt)


class PagedQuery:
    def resolve_recent(self, info, page_size):
        # The filter is built by the application; the resolver argument only
        # bounds the result size.
        active = build_active_filter()
        # ok: vygl.python.graphql.resolver-nosql-injection
        return list(db.users.find(active, limit=page_size))
