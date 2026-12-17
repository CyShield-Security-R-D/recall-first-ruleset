"""Vault migration: reads records written by the old desktop client and reseals them."""
import os

import Crypto.Cipher.Blowfish
from Crypto.Cipher import AES
from Crypto.Cipher import Blowfish
from Cryptodome.Cipher import Blowfish as BlowfishDome
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

V1_PASSPHRASE_KEY = b"example-not-a-secret"
V1_HEADER = b"VLT1"


def open_v1_record(blob):
    iv, body = blob[len(V1_HEADER):len(V1_HEADER) + 8], blob[len(V1_HEADER) + 8:]
    # ruleid: vygl.python.crypto.crypto-cipher-blowfish
    reader = Blowfish.new(V1_PASSPHRASE_KEY, Blowfish.MODE_CBC, iv)
    padded = reader.decrypt(body)
    return padded[:-padded[-1]]


def open_v2_record(blob):
    counter_prefix, body = blob[:4], blob[4:]
    # ruleid: vygl.python.crypto.crypto-cipher-blowfish
    reader = BlowfishDome.new(V1_PASSPHRASE_KEY, BlowfishDome.MODE_CTR, nonce=counter_prefix)
    return reader.decrypt(body)


def open_export_bundle(blob, bundle_key):
    # ruleid: vygl.python.crypto.crypto-cipher-blowfish
    reader = Crypto.Cipher.Blowfish.new(
        bundle_key,
        Crypto.Cipher.Blowfish.MODE_ECB,
    )
    return reader.decrypt(blob)


def legacy_block_size():
    # ok: vygl.python.crypto.crypto-cipher-blowfish
    return Blowfish.block_size


def seal_v3_record(plain, vault_key):
    # ok: vygl.python.crypto.crypto-cipher-blowfish
    sealer = AES.new(vault_key, AES.MODE_GCM)
    body, tag = sealer.encrypt_and_digest(plain)
    return b"VLT3" + sealer.nonce + tag + body


def seal_v4_record(plain, vault_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-cipher-blowfish
    sealed = ChaCha20Poly1305(vault_key).encrypt(nonce, plain, b"vault-v4")
    return b"VLT4" + nonce + sealed


def migrate(blob, vault_key):
    if blob.startswith(V1_HEADER):
        return seal_v4_record(open_v1_record(blob), vault_key)
    return seal_v4_record(open_v2_record(blob), vault_key)
