"""Backup exporter that can still produce archives for the old restore appliance."""
import os

from cryptography.hazmat.decrepit.ciphers.algorithms import Blowfish as DecrepitBlowfish
from cryptography.hazmat.primitives import padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.ciphers.algorithms import Blowfish

APPLIANCE_KEY = b"example-not-a-secret"


def _pad64(data):
    padder = padding.PKCS7(64).padder()
    return padder.update(data) + padder.finalize()


def export_for_appliance(archive_bytes):
    iv = os.urandom(8)
    # ruleid: vygl.python.crypto.crypto-hazmat-cipher-blowfish
    job = Cipher(algorithms.Blowfish(APPLIANCE_KEY), modes.CBC(iv)).encryptor()
    return iv + job.update(_pad64(archive_bytes)) + job.finalize()


def export_for_appliance_streaming(chunks):
    iv = os.urandom(8)
    # ruleid: vygl.python.crypto.crypto-hazmat-cipher-blowfish
    job = Cipher(Blowfish(APPLIANCE_KEY), modes.CFB(iv)).encryptor()
    yield iv
    for chunk in chunks:
        yield job.update(chunk)
    yield job.finalize()


def export_for_appliance_new_layout(archive_bytes):
    iv = os.urandom(8)
    # todoruleid: vygl.python.crypto.crypto-hazmat-cipher-blowfish
    job = Cipher(DecrepitBlowfish(APPLIANCE_KEY), modes.CBC(iv)).encryptor()
    return iv + job.update(_pad64(archive_bytes)) + job.finalize()


def export_archive(archive_bytes, archive_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-hazmat-cipher-blowfish
    job = Cipher(algorithms.AES(archive_key), modes.GCM(nonce)).encryptor()
    body = job.update(archive_bytes) + job.finalize()
    return nonce + job.tag + body


def export_archive_aead(archive_bytes, archive_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-hazmat-cipher-blowfish
    return nonce + AESGCM(archive_key).encrypt(nonce, archive_bytes, b"backup-v3")
