import hmac


def verify_digest(key, msg, provided):
    expected = hmac.new(key, msg, "sha256").hexdigest()
    # ruleid: vygl.python.stdlib.hmac-non-constant-compare
    return expected == provided


def verify_signature(signature, computed):
    # ruleid: vygl.python.stdlib.hmac-non-constant-compare
    if signature != computed:
        raise ValueError("bad signature")
    return True


def verify_token(token, stored):
    # ruleid: vygl.python.stdlib.hmac-non-constant-compare
    return token == stored


def verify_header(request, server_secret):
    # ruleid: vygl.python.stdlib.hmac-non-constant-compare
    return request.headers.get("X-Api-Key") == server_secret


def verify_inline(key, msg, provided):
    # ruleid: vygl.python.stdlib.hmac-non-constant-compare
    return hmac.new(key, msg, "sha256").digest() == provided


def safe_compare(key, msg, provided):
    expected = hmac.new(key, msg, "sha256").hexdigest()
    # ok: vygl.python.stdlib.hmac-non-constant-compare
    return hmac.compare_digest(expected, provided)


def compare_counts(count, limit):
    # ok: vygl.python.stdlib.hmac-non-constant-compare
    return count == limit
