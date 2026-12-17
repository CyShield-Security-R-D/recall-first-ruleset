import os

from flask import Flask

app = Flask(__name__)

# ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
app.config["DEBUG"] = True

# ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
app.config.update(DEBUG=True)

# ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
app.config["PROPAGATE_EXCEPTIONS"] = True

# ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
app.secret_key = "super-secret-dev-key-123"

# ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
app.config["JWT_SECRET_KEY"] = "hardcoded-jwt-key"

# ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
app.config.from_mapping(SECRET_KEY="from-mapping-secret")


def run_dev():
    # ruleid: vygl.python.flask.debug-and-secret-via-env-or-config
    app.run(host="0.0.0.0", debug=True)


def run_prod():
    # ok: vygl.python.flask.debug-and-secret-via-env-or-config
    app.run(host="0.0.0.0", debug=False)


# ok: vygl.python.flask.debug-and-secret-via-env-or-config
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
