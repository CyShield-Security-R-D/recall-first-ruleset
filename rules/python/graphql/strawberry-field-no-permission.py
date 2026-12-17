import strawberry


@strawberry.type
class Query:
    # ruleid: vygl.python.graphql.strawberry-field-no-permission
    @strawberry.field
    def admin_users(self) -> list:
        return load_all_users()

    # ruleid: vygl.python.graphql.strawberry-field-no-permission
    @strawberry.field
    def billing_account(self) -> str:
        return load_billing()


@strawberry.type
class Mutation:
    # ruleid: vygl.python.graphql.strawberry-field-no-permission
    @strawberry.mutation
    def rotate_token(self) -> str:
        return new_token()


@strawberry.type
class SafeQuery:
    # ok: vygl.python.graphql.strawberry-field-no-permission
    @strawberry.field(permission_classes=[IsAuthenticated])
    def admin_users(self) -> list:
        return load_all_users()

    # ok: vygl.python.graphql.strawberry-field-no-permission
    @strawberry.field
    def user_profile(self, info) -> str:
        user = info.context.user
        return user.profile

    # ok: vygl.python.graphql.strawberry-field-no-permission
    @strawberry.field
    def public_banner(self) -> str:
        return "welcome"
