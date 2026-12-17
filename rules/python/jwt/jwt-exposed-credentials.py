import os
import time

import jwt

SIGNING_KEY = os.environ["TOKEN_SIGNING_KEY"]


def issue_login_token(member):
    # ruleid: vygl.python.jwt.jwt-exposed-credentials
    return jwt.encode(
        {"sub": member.id, "password": member.password_hash, "exp": time.time() + 900},
        SIGNING_KEY,
        algorithm="HS256",
    )


def issue_integration_token(integration):
    # ruleid: vygl.python.jwt.jwt-exposed-credentials
    return jwt.encode({"iss": "billing", "api_key": integration.key}, SIGNING_KEY, algorithm="HS256")


def issue_oauth_token(app_record):
    # ruleid: vygl.python.jwt.jwt-exposed-credentials
    return jwt.encode(payload={"aud": app_record.name, "client_secret": app_record.secret}, key=SIGNING_KEY)


def issue_session_token(member):
    # ok: vygl.python.jwt.jwt-exposed-credentials
    return jwt.encode({"sub": member.id, "roles": member.roles, "exp": time.time() + 900}, SIGNING_KEY, algorithm="HS256")


def issue_reset_token(member):
    # ok: vygl.python.jwt.jwt-exposed-credentials
    return jwt.encode({"sub": member.id, "purpose": "password-reset"}, SIGNING_KEY, algorithm="HS256")


def read_token(raw):
    # ok: vygl.python.jwt.jwt-exposed-credentials
    return jwt.decode(raw, SIGNING_KEY, algorithms=["HS256"])
