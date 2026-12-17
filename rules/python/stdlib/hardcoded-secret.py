import os

import psycopg2


# ruleid: vygl.python.stdlib.hardcoded-secret
DB_PASSWORD = "s3cr3tP@ssw0rd"

# ruleid: vygl.python.stdlib.hardcoded-secret
API_KEY = "abcdef1234567890deadbeef"

# ruleid: vygl.python.stdlib.hardcoded-secret
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"

# ruleid: vygl.python.stdlib.hardcoded-secret
GITHUB_TOKEN = "ghp_ABCDEFGHIJKLMNOPQRSTUVWXYZ012345"

# ruleid: vygl.python.stdlib.hardcoded-secret
STRIPE_KEY = "sk_live_ABCDEFGHIJKLMNOPQRSTUVWX"

# ruleid: vygl.python.stdlib.hardcoded-secret
PRIVATE_KEY = "-----BEGIN RSA PRIVATE KEY-----\nMIIE..."


def connect():
    # ruleid: vygl.python.stdlib.hardcoded-secret
    return psycopg2.connect(host="db", password="hunter2hunter2")


# ok: vygl.python.stdlib.hardcoded-secret
DB_PASSWORD_ENV = os.environ.get("DB_PASSWORD")

# ok: vygl.python.stdlib.hardcoded-secret
API_KEY_PLACEHOLDER = "CHANGEME"

# ok: vygl.python.stdlib.hardcoded-secret
SECRET_TEMPLATE = "your-secret-here"

# ok: vygl.python.stdlib.hardcoded-secret
reset_url_token = "set-password"

# ok: vygl.python.stdlib.hardcoded-secret
INTERNAL_RESET_SESSION_TOKEN = "_password_reset_token"


def connect_env():
    # ok: vygl.python.stdlib.hardcoded-secret
    return psycopg2.connect(host="db", password=os.environ["DB_PASSWORD"])


_FALLBACK_SIGNING_SECRET = "dev-secret-change-me"
# ruleid: vygl.python.stdlib.hardcoded-secret
JWT_SIGNING = os.environ.get("PLATFORM_JWT_SECRET", _FALLBACK_SIGNING_SECRET)
# ok: vygl.python.stdlib.hardcoded-secret
JWT_REQUIRED = os.environ.get("PLATFORM_JWT_SECRET")
# ok: vygl.python.stdlib.hardcoded-secret
LISTEN_PORT = os.environ.get("PORT", "8080")
# ok: vygl.python.stdlib.hardcoded-secret
OPTIONAL_SECRET = os.environ.get("APP_SECRET", "")
# ok: vygl.python.stdlib.hardcoded-secret
GENERATED = os.environ.get("JWT_SECRET", secrets.token_hex(32))
