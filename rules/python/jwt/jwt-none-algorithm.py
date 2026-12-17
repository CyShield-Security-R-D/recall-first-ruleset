import jwt


def export_claims_unsigned(claims):
    # ruleid: vygl.python.jwt.jwt-none-algorithm
    return jwt.encode(claims, None, algorithm="none")


def export_claims_unsigned_upper(claims):
    # ruleid: vygl.python.jwt.jwt-none-algorithm
    return jwt.encode(claims, key="", algorithm='NONE')


def import_claims_unverified(compact):
    # ruleid: vygl.python.jwt.jwt-none-algorithm
    return jwt.decode(compact, options={"verify_signature": False}, algorithms=["none"])


def export_claims(claims, signing_key):
    # ok: vygl.python.jwt.jwt-none-algorithm
    return jwt.encode(claims, signing_key, algorithm="ES256")


def import_claims(compact, verify_key):
    # ok: vygl.python.jwt.jwt-none-algorithm
    return jwt.decode(compact, verify_key, algorithms=["ES256", "RS256"], audience="reports")


def peek_header(compact):
    # ok: vygl.python.jwt.jwt-none-algorithm
    return jwt.get_unverified_header(compact)
