import ariadne
from ariadne import graphql_sync
from ariadne.asgi import GraphQL


# ruleid: vygl.python.graphql.debug-mode-enabled
app = GraphQL(schema, debug=True)

# ruleid: vygl.python.graphql.debug-mode-enabled
app2 = ariadne.asgi.GraphQL(schema, introspection=False, debug=True)


def handle(request):
    # ruleid: vygl.python.graphql.debug-mode-enabled
    return graphql_sync(schema, request.json, debug=True)


def run_query(schema, doc):
    # ruleid: vygl.python.graphql.debug-mode-enabled
    return schema.execute(doc, debug=True)


# ok: vygl.python.graphql.debug-mode-enabled
prod = GraphQL(schema, debug=False)


def handle_prod(request):
    # ok: vygl.python.graphql.debug-mode-enabled
    return graphql_sync(schema, request.json, debug=False)
