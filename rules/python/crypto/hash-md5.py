"""Photo library service: legacy logins, share links and upload de-duplication."""
import hashlib
from hashlib import md5

SHARE_LINK_SALT = "example-not-a-secret"


def check_legacy_password(stored_hex, attempt):
    # ruleid: vygl.python.crypto.hash-md5
    return hashlib.md5(attempt.encode("utf-8")).hexdigest() == stored_hex


def share_link_token(album_id, owner_id):
    # ruleid: vygl.python.crypto.hash-md5
    digest = md5(f"{album_id}:{owner_id}:{SHARE_LINK_SALT}".encode())
    return digest.hexdigest()[:16]


def sign_webhook_body(body_chunks):
    # ruleid: vygl.python.crypto.hash-md5
    running = hashlib.md5()
    for chunk in body_chunks:
        running.update(chunk)
    return running.hexdigest()


def upload_fingerprint(path):
    # todook: vygl.python.crypto.hash-md5
    running = hashlib.md5(usedforsecurity=False)
    with open(path, "rb") as fh:
        for block in iter(lambda: fh.read(1 << 16), b""):
            running.update(block)
    return running.hexdigest()


def cache_bucket(key):
    # todook: vygl.python.crypto.hash-md5
    return md5(key.encode(), usedforsecurity=False).digest()[0] % 32


def share_link_token_v2(album_id, owner_id):
    # ok: vygl.python.crypto.hash-md5
    digest = hashlib.sha256(f"{album_id}:{owner_id}:{SHARE_LINK_SALT}".encode())
    return digest.hexdigest()[:32]
