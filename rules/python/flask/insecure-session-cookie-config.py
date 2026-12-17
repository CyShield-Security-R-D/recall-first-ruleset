from flask import Flask

app = Flask(__name__)

# ruleid: vygl.python.flask.insecure-session-cookie-config
app.config["SESSION_COOKIE_SECURE"] = False

# ruleid: vygl.python.flask.insecure-session-cookie-config
app.config["SESSION_COOKIE_HTTPONLY"] = False

# ruleid: vygl.python.flask.insecure-session-cookie-config
app.config["SESSION_COOKIE_SAMESITE"] = "None"

# ruleid: vygl.python.flask.insecure-session-cookie-config
app.config["REMEMBER_COOKIE_SECURE"] = False


def configure(other):
    # ruleid: vygl.python.flask.insecure-session-cookie-config
    other.config.update(SESSION_COOKIE_SECURE=False, SESSION_COOKIE_HTTPONLY=False)
    return other


# ok: vygl.python.flask.insecure-session-cookie-config
app.config["SESSION_COOKIE_SECURE"] = True

# ok: vygl.python.flask.insecure-session-cookie-config
app.config.update(
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)
