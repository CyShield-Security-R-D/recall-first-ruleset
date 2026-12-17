from flask import Flask
from flask_wtf.csrf import CSRFProtect

booking = Flask(__name__)
guard = CSRFProtect()

# ruleid: vygl.python.flask.wtf-csrf-protection-disabled
booking.config["WTF_CSRF_ENABLED"] = False


class StagingSettings:
    SESSION_COOKIE_SECURE = True
    # ruleid: vygl.python.flask.wtf-csrf-protection-disabled
    WTF_CSRF_ENABLED = False


def build_admin_site():
    admin = Flask("admin")
    # ruleid: vygl.python.flask.wtf-csrf-protection-disabled
    admin.config.update(SECRET_KEY="rotate-me", WTF_CSRF_ENABLED=False)
    return admin


def build_partner_site(overrides):
    partner = Flask("partner")
    # ruleid: vygl.python.flask.wtf-csrf-protection-disabled
    partner.config.from_mapping(overrides, WTF_CSRF_ENABLED=False)
    return partner


def build_site_for_unit_tests():
    under_test = Flask("under_test")
    # ok: vygl.python.flask.wtf-csrf-protection-disabled
    under_test.config.update(TESTING=True, WTF_CSRF_ENABLED=False)
    return under_test


def build_public_site():
    public = Flask("public")
    # ok: vygl.python.flask.wtf-csrf-protection-disabled
    public.config["WTF_CSRF_ENABLED"] = True
    # ok: vygl.python.flask.wtf-csrf-protection-disabled
    public.config["WTF_CSRF_TIME_LIMIT"] = 1800
    guard.init_app(public)
    return public
