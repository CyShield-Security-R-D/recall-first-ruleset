import crypt
import hashlib
import hmac


def password_digest(password):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return hashlib.md5(password.encode()).hexdigest()


def file_signature(data):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return hashlib.sha1(data).hexdigest()


def via_new(data):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return hashlib.new("md5", data).hexdigest()


def via_new_sha1(data):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return hashlib.new("SHA1", data).hexdigest()


def weak_hmac(key, msg):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return hmac.new(key, msg, digestmod=hashlib.md5).hexdigest()


def weak_hmac_str(key, msg):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return hmac.new(key, msg, digestmod="sha1").hexdigest()


def des_password(password):
    # ruleid: vygl.python.stdlib.hashlib-weak-hash
    return crypt.crypt(password)


def secure_digest(data):
    # ok: vygl.python.stdlib.hashlib-weak-hash
    return hashlib.sha256(data).hexdigest()


def strong_hmac(key, msg):
    # ok: vygl.python.stdlib.hashlib-weak-hash
    return hmac.new(key, msg, digestmod=hashlib.sha256).hexdigest()


def non_security_cache_key(data):
    # ok: vygl.python.stdlib.hashlib-weak-hash
    return hashlib.md5(data, usedforsecurity=False).hexdigest()
