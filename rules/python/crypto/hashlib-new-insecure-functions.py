"""Firmware image verification with a per-vendor digest algorithm."""
import hashlib

OLD_VENDOR_ALGO = "md5"


def verify_vendor_image(image, expected_hex):
    # ruleid: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new("md5", image).hexdigest() == expected_hex


def verify_vendor_image_upper(image, expected_hex):
    # ruleid: vygl.python.crypto.hashlib-new-insecure-functions
    hasher = hashlib.new("MD5")
    hasher.update(image)
    return hasher.hexdigest() == expected_hex


def verify_bootloader(image, expected_hex):
    # ruleid: vygl.python.crypto.hashlib-new-insecure-functions
    hasher = hashlib.new(name="md4")
    hasher.update(image)
    return hasher.hexdigest() == expected_hex


def manifest_digest_v1(manifest):
    # ruleid: vygl.python.crypto.hashlib-new-insecure-functions
    hasher = hashlib.new('sha1')
    hasher.update(manifest)
    return hasher.digest()


def manifest_digest_v1b(manifest):
    # ruleid: vygl.python.crypto.hashlib-new-insecure-functions
    hasher = hashlib.new(name='SHA1')
    hasher.update(manifest)
    return hasher.digest()


def manifest_digest_v1c(manifest):
    # todoruleid: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new("sha1", manifest).digest()


def manifest_digest_v1d(manifest):
    # todoruleid: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new(name="sha1", data=manifest).digest()


def verify_old_vendor_image(image, expected_hex):
    # ruleid: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new(OLD_VENDOR_ALGO, image).hexdigest() == expected_hex


def manifest_digest_v2(manifest):
    # ok: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new("sha256", manifest).digest()


def manifest_digest_v3(manifest):
    # ok: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new(name="sha3_256", data=manifest).digest()


def image_cache_key(image):
    # todook: vygl.python.crypto.hashlib-new-insecure-functions
    return hashlib.new("md5", image, usedforsecurity=False).hexdigest()
