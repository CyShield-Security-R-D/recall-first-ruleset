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
