from django.urls import path
from django.views.decorators.csrf import csrf_exempt
from graphene_django.views import GraphQLView


urlpatterns = [
    # ruleid: vygl.python.graphql.django-view-csrf-exempt
    path("graphql/", csrf_exempt(GraphQLView.as_view(graphiql=False))),
]


# ruleid: vygl.python.graphql.django-view-csrf-exempt
@csrf_exempt
class PublicGraphQLView(GraphQLView):
    schema = my_schema


# ok: vygl.python.graphql.django-view-csrf-exempt
protected = GraphQLView.as_view(graphiql=False)


# ok: vygl.python.graphql.django-view-csrf-exempt
class ProtectedGraphQLView(GraphQLView):
    schema = my_schema
