from pyramid.config import Configurator


def make_intranet_app(global_config, **settings):
    setup = Configurator(settings=settings)
    # ruleid: vygl.python.pyramid-csrf.csrf-check-disabled-globally
    setup.set_default_csrf_options(require_csrf=False)
    setup.scan("intranet.views")
    return setup.make_wsgi_app()


def includeme(registry_config):
    # ruleid: vygl.python.pyramid-csrf.csrf-check-disabled-globally
    registry_config.set_default_csrf_options(token="csrf", require_csrf=False, header="X-XSRF")


def make_public_app(global_config, **settings):
    setup = Configurator(settings=settings)
    # ok: vygl.python.pyramid-csrf.csrf-check-disabled-globally
    setup.set_default_csrf_options(require_csrf=True)
    setup.scan("public.views")
    return setup.make_wsgi_app()


def make_api_app(global_config, **settings):
    setup = Configurator(settings=settings)
    # ok: vygl.python.pyramid-csrf.csrf-check-disabled-globally
    setup.set_default_csrf_options(require_csrf=True, safe_methods=("GET", "HEAD"))
    # ok: vygl.python.pyramid-csrf.csrf-check-disabled-globally
    setup.add_view("api.views.ping", route_name="ping", require_csrf=False)
    return setup.make_wsgi_app()
