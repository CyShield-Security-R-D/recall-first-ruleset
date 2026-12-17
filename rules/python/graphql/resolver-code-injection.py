# A function that only follows the resolve_* naming convention, in code that
# has not imported a GraphQL library, is not a resolver.
def resolve_gateway_url(cfg, info, stored):
    # ok: vygl.python.graphql.resolver-code-injection
    return eval(stored)


# The schema base class is re-exported by a project module: still a resolver, even
# though no GraphQL library is imported directly here.
class LocalBaseQuery(schema_base.ObjectType):
    def resolve_lookup(self, info, url):
        # ruleid: vygl.python.graphql.resolver-code-injection
        return eval(url)


import ast
import pickle

import strawberry
import yaml


class Query:
    def resolve_calc(self, info, expr):
        # ruleid: vygl.python.graphql.resolver-code-injection
        return eval(expr)


def resolve_run(obj, info, code):
    # ruleid: vygl.python.graphql.resolver-code-injection
    exec(code)


class LoadState:
    def mutate(self, info, blob):
        # ruleid: vygl.python.graphql.resolver-code-injection
        return pickle.loads(blob)


def resolve_config(obj, info):
    raw = info.variable_values["yaml"]
    # ruleid: vygl.python.graphql.resolver-code-injection
    return yaml.load(raw, Loader=yaml.FullLoader)


@strawberry.type
class StrawQuery:
    @strawberry.field
    def evaluate(self, formula: str) -> str:
        # ruleid: vygl.python.graphql.resolver-code-injection
        return str(eval(formula))


class SafeQuery:
    def resolve_calc(self, info, expr):
        # ok: vygl.python.graphql.resolver-code-injection
        return ast.literal_eval(expr)


def render_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter). The old rule
    # sourced any `kwargs.get(...)`; anchored to the resolver **kwargs param it
    # no longer is, so this out-of-scope call is not flagged by THIS rule.
    formula = kwargs.get("formula")
    # ok: vygl.python.graphql.resolver-code-injection
    return eval(formula)
