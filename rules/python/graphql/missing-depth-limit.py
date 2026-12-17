import strawberry
from ariadne.asgi import GraphQL
from graphene.validation import depth_limit_validator
from strawberry.extensions import MaxTokensLimiter, QueryDepthLimiter
from strawberry.fastapi import GraphQLRouter


# ruleid: vygl.python.graphql.missing-depth-limit
app = GraphQL(schema)

# ruleid: vygl.python.graphql.missing-depth-limit
router = GraphQLRouter(schema)

# ruleid: vygl.python.graphql.missing-depth-limit
sch = strawberry.Schema(query=Query)


# ok: vygl.python.graphql.missing-depth-limit
safe_app = GraphQL(schema, validation_rules=[depth_limit_validator(10)])

# ok: vygl.python.graphql.missing-depth-limit
safe_schema = strawberry.Schema(
    query=Query,
    extensions=[QueryDepthLimiter(max_depth=10), MaxTokensLimiter(max_token_count=1000)],
)
