from pyramid.config import Configurator
from pyramid.session import SignedCookieSessionFactory


def build_dashboard(global_config, **settings):
    wiring = Configurator(settings=settings)
    wiring.set_session_factory(SignedCookieSessionFactory(settings["session.secret"]))
    # ruleid: vygl.python.pyramid.csrf-origin-check-disabled-globally
    wiring.set_default_csrf_options(require_csrf=True, check_origin=False)
    return wiring.make_wsgi_app()


def includeme(wiring):
    # ruleid: vygl.python.pyramid.csrf-origin-check-disabled-globally
    wiring.set_default_csrf_options(check_origin=False)


def build_storefront(global_config, **settings):
    wiring = Configurator(settings=settings)
    # ok: vygl.python.pyramid.csrf-origin-check-disabled-globally
    wiring.set_default_csrf_options(require_csrf=True, check_origin=True)
    return wiring.make_wsgi_app()


def build_backoffice(global_config, **settings):
    wiring = Configurator(settings=settings)
    # ok: vygl.python.pyramid.csrf-origin-check-disabled-globally
    wiring.set_default_csrf_options(require_csrf=True, token="_csrf")
    return wiring.make_wsgi_app()
