import os
from datetime import datetime, timedelta, timezone

import jwt


def expiry(minutes):
    return datetime.now(timezone.utc) + timedelta(minutes=minutes)


def mint_download_grant(file_id):
    # ruleid: vygl.python.jwt.jwt-hardcoded-secret
    return jwt.encode({"file": file_id, "exp": expiry(5)}, "grant-signing-key-2021", algorithm="HS256")


def mint_webhook_assertion(endpoint):
    claims = {"aud": endpoint, "exp": expiry(1)}
    # ruleid: vygl.python.jwt.jwt-hardcoded-secret
    return jwt.encode(claims, key="s3cr3t-webhook", algorithm="HS512")


def mint_download_grant_from_env(file_id):
    grant_key = os.environ["GRANT_SIGNING_KEY"]
    # ok: vygl.python.jwt.jwt-hardcoded-secret
    return jwt.encode({"file": file_id, "exp": expiry(5)}, grant_key, algorithm="HS256")


def mint_assertion_with_keyfile(endpoint, keyfile):
    with open(keyfile, "rb") as handle:
        private_pem = handle.read()
    # ok: vygl.python.jwt.jwt-hardcoded-secret
    return jwt.encode({"aud": endpoint, "exp": expiry(1)}, key=private_pem, algorithm="RS256")
