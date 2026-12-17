from django.contrib.auth.hashers import make_password
from django.core import signing
from django.core.signing import Signer

# ruleid: vygl.python.django.weak-hasher-and-signing
PASSWORD_HASHERS = [
    "django.contrib.auth.hashers.MD5PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]


def hash_pw(pw):
    # ruleid: vygl.python.django.weak-hasher-and-signing
    return make_password(pw, hasher="md5")


def make_signer():
    # ruleid: vygl.python.django.weak-hasher-and-signing
    return Signer(key="hardcoded-signing-key-1234567890")


def make_ts_signer():
    # ruleid: vygl.python.django.weak-hasher-and-signing
    return signing.TimestampSigner(key="another-hardcoded-key")


# ok: vygl.python.django.weak-hasher-and-signing
PASSWORD_HASHERS_SAFE = [
    "django.contrib.auth.hashers.Argon2PasswordHasher",
    "django.contrib.auth.hashers.PBKDF2PasswordHasher",
]


def hash_pw_safe(pw):
    # ok: vygl.python.django.weak-hasher-and-signing
    return make_password(pw)
