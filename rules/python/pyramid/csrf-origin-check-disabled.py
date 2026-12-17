from pyramid.httpexceptions import HTTPFound
from pyramid.view import view_config, view_defaults


# ruleid: vygl.python.pyramid.csrf-origin-check-disabled
@view_config(route_name="profile_update", request_method="POST", check_origin=False)
def profile_update(request):
    request.user.nickname = request.POST["nickname"]
    return HTTPFound(request.route_url("profile"))


# ruleid: vygl.python.pyramid.csrf-origin-check-disabled
@view_defaults(route_name="newsletter", check_origin=False)
class NewsletterViews:
    def __init__(self, request):
        self.request = request


def register_views(wiring):
    # ruleid: vygl.python.pyramid.csrf-origin-check-disabled
    wiring.add_view("portal.views.avatar_upload", route_name="avatar", check_origin=False)
    # ok: vygl.python.pyramid.csrf-origin-check-disabled
    wiring.add_view("portal.views.avatar_remove", route_name="avatar_remove", check_origin=True)


# ok: vygl.python.pyramid.csrf-origin-check-disabled
@view_config(route_name="profile_delete", request_method="POST", require_csrf=True)
def profile_delete(request):
    request.user.deactivate()
    return HTTPFound(request.route_url("goodbye"))


# ok: vygl.python.pyramid.csrf-origin-check-disabled
@view_config(route_name="profile", renderer="templates/profile.jinja2", check_origin=True)
def profile(request):
    return {"member": request.user}
