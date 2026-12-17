"""Reads plugin settings files that the old agent obfuscated before writing to disk."""
import os

import Crypto.Cipher.XOR as xor_cipher
from Crypto.Cipher import AES
from Crypto.Cipher import XOR
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

OBFUSCATION_PAD = b"example-not-a-secret"


def load_plugin_settings(path):
    with open(path, "rb") as fh:
        blob = fh.read()
    # ruleid: vygl.python.crypto.crypto-cipher-xor
    pad = XOR.new(OBFUSCATION_PAD)
    return pad.decrypt(blob).decode("utf-8")


def save_plugin_settings_legacy(path, text):
    # ruleid: vygl.python.crypto.crypto-cipher-xor
    pad = xor_cipher.new(OBFUSCATION_PAD[:8])
    with open(path, "wb") as fh:
        fh.write(pad.encrypt(text.encode("utf-8")))


def save_plugin_settings(path, text, settings_key):
    # ok: vygl.python.crypto.crypto-cipher-xor
    box = AES.new(settings_key, AES.MODE_GCM)
    body, tag = box.encrypt_and_digest(text.encode("utf-8"))
    with open(path, "wb") as fh:
        fh.write(box.nonce + tag + body)


def save_plugin_settings_v2(path, text, settings_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-cipher-xor
    sealed = ChaCha20Poly1305(settings_key).encrypt(nonce, text.encode("utf-8"), path.encode())
    with open(path, "wb") as fh:
        fh.write(nonce + sealed)
