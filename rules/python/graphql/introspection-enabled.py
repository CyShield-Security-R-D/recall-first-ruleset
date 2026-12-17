import ariadne
from ariadne.asgi import GraphQL
from ariadne.explorer import ExplorerGraphiQL
from strawberry.fastapi import GraphQLRouter


# ruleid: vygl.python.graphql.introspection-enabled
app = GraphQL(schema, introspection=True)

# ruleid: vygl.python.graphql.introspection-enabled
app2 = ariadne.asgi.GraphQL(schema, introspection=True, debug=False)

# ruleid: vygl.python.graphql.introspection-enabled
app3 = GraphQL(schema, explorer=ExplorerGraphiQL())

# ruleid: vygl.python.graphql.introspection-enabled
router = GraphQLRouter(schema, graphiql=True)

# ruleid: vygl.python.graphql.introspection-enabled
explorer = ExplorerPlayground(title="Playground")


# ok: vygl.python.graphql.introspection-enabled
prod_app = GraphQL(schema, introspection=False)

# ok: vygl.python.graphql.introspection-enabled
prod_router = GraphQLRouter(schema, graphiql=False)
