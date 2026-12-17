from graphql_jwt.decorators import login_required


class Query:
    # ruleid: vygl.python.graphql.resolver-missing-auth
    def resolve_all_users(self, info):
        return User.objects.all()

    # ruleid: vygl.python.graphql.resolver-missing-auth
    def resolve_admin_secret(self, info):
        return load_secret()


# ruleid: vygl.python.graphql.resolver-missing-auth
def resolve_user_account(obj, info, user_id):
    return Account.objects.get(user_id=user_id)


class SafeQuery:
    @login_required
    # ok: vygl.python.graphql.resolver-missing-auth
    def resolve_all_users(self, info):
        return User.objects.all()

    # ok: vygl.python.graphql.resolver-missing-auth
    def resolve_my_profile(self, info):
        user = info.context.user
        return user.profile

    # ok: vygl.python.graphql.resolver-missing-auth
    def resolve_public_posts(self, info):
        return Post.objects.filter(public=True)
