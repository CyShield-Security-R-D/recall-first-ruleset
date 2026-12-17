from pyramid.config import Configurator
from pyramid.view import view_config, view_defaults


# ruleid: vygl.python.pyramid.csrf-check-disabled
@view_config(route_name="basket_add", request_method="POST", renderer="json", require_csrf=False)
def basket_add(request):
    request.basket.add(request.json_body["sku"])
    return {"items": len(request.basket)}


# ruleid: vygl.python.pyramid.csrf-check-disabled
@view_defaults(route_name="wishlist", require_csrf=False)
class WishlistViews:
    def __init__(self, request):
        self.request = request


def wire_routes(setup: Configurator):
    # ruleid: vygl.python.pyramid.csrf-check-disabled
    setup.add_view("shop.views.checkout", route_name="checkout", require_csrf=False)
    # ruleid: vygl.python.pyramid.csrf-check-disabled
    setup.set_default_csrf_options(require_csrf=False)


# ok: vygl.python.pyramid.csrf-check-disabled
@view_config(route_name="basket_clear", request_method="POST", renderer="json", require_csrf=True)
def basket_clear(request):
    request.basket.clear()
    return {"items": 0}


# ok: vygl.python.pyramid.csrf-check-disabled
@view_config(route_name="basket_show", request_method="GET", renderer="templates/basket.pt")
def basket_show(request):
    return {"basket": request.basket}


def wire_safe_routes(setup: Configurator):
    # ok: vygl.python.pyramid.csrf-check-disabled
    setup.add_view("shop.views.refund", route_name="refund", require_csrf=True)
