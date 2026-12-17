def view_admin(user):
    # ruleid: vygl.python.stdlib.assert-security-check
    assert user.is_authenticated, "must be logged in"
    return render_admin()


def delete_resource(user, resource):
    # ruleid: vygl.python.stdlib.assert-security-check
    assert user.has_permission("delete"), "forbidden"
    resource.delete()


def admin_only(user):
    # ruleid: vygl.python.stdlib.assert-security-check
    assert user.is_superuser
    return render_admin()


def check_token(token, expected_token):
    # ruleid: vygl.python.stdlib.assert-security-check
    assert token == expected_token
    return True


def check_login(username, password):
    # ruleid: vygl.python.stdlib.assert-security-check
    assert authenticate(username, password)
    return True


def check_role(user):
    # ruleid: vygl.python.stdlib.assert-security-check
    assert user.role == "admin"
    return render_admin()


def safe_authz(user):
    # ok: vygl.python.stdlib.assert-security-check
    if not user.is_authenticated:
        raise PermissionError("must be logged in")
    return render_admin()


def assert_on_invariant(items):
    # ok: vygl.python.stdlib.assert-security-check
    assert len(items) > 0
    return items[0]


def test_equality_assertion(result, expected):
    # ok: vygl.python.stdlib.assert-security-check
    assert result == expected, "computation wrong"


def assert_config_version(cfg):
    # ok: vygl.python.stdlib.assert-security-check
    assert cfg.version == "1.0", "unsupported"


def authenticate(username, password):
    return True


def render_admin():
    return "admin"
