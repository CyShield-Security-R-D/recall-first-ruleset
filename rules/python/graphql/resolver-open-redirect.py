import strawberry
from django.http import HttpResponseRedirect
from flask import redirect
from starlette.responses import RedirectResponse


class Query:
    def resolve_go(self, info, next):
        # ruleid: vygl.python.graphql.resolver-open-redirect
        return redirect(next)


def resolve_callback(obj, info, return_to):
    # ruleid: vygl.python.graphql.resolver-open-redirect
    return HttpResponseRedirect(return_to)


class LoginRedirect:
    def mutate(self, info, dest):
        # ruleid: vygl.python.graphql.resolver-open-redirect
        return RedirectResponse(dest)


def resolve_forward(obj, info):
    url = info.variable_values["url"]
    # ruleid: vygl.python.graphql.resolver-open-redirect
    return redirect(url)


@strawberry.type
class StrawQuery:
    @strawberry.field
    def land(self, target: str) -> object:
        # ruleid: vygl.python.graphql.resolver-open-redirect
        return RedirectResponse(target)


class SafeQuery:
    def resolve_go(self, info, next):
        # ok: vygl.python.graphql.resolver-open-redirect
        return redirect("/dashboard")


def go_defaults(**kwargs):
    # Plain helper, NOT a GraphQL resolver (no info parameter); anchored kwargs
    # sourcing means this out-of-scope call is not flagged by THIS rule.
    dest = kwargs.get("next")
    # ok: vygl.python.graphql.resolver-open-redirect
    return redirect(dest)
