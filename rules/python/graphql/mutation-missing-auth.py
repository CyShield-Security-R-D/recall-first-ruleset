import graphene
import strawberry
from graphql_jwt.decorators import login_required


class DeleteUser(graphene.Mutation):
    # ruleid: vygl.python.graphql.mutation-missing-auth
    def mutate(self, info, user_id):
        User.objects.filter(id=user_id).delete()
        return DeleteUser(ok=True)


class PromoteAdmin(graphene.Mutation):
    # ruleid: vygl.python.graphql.mutation-missing-auth
    def mutate(self, info):
        User.objects.update(is_admin=True)
        return PromoteAdmin(ok=True)


@strawberry.type
class Mutation:
    # ruleid: vygl.python.graphql.mutation-missing-auth
    @strawberry.mutation
    def reset_password(self, email: str) -> bool:
        send_reset(email)
        return True


class SafeDecorated(graphene.Mutation):
    @login_required
    # ok: vygl.python.graphql.mutation-missing-auth
    def mutate(self, info, user_id):
        User.objects.filter(id=user_id).delete()
        return SafeDecorated(ok=True)


class SafeContextCheck(graphene.Mutation):
    # ok: vygl.python.graphql.mutation-missing-auth
    def mutate(self, info, user_id):
        user = info.context.user
        if not user.is_authenticated:
            raise PermissionError("auth required")
        User.objects.filter(id=user_id).delete()
        return SafeContextCheck(ok=True)
