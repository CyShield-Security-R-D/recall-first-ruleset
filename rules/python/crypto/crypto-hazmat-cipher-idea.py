"""Mailbox importer for messages encrypted by an old desktop mail plugin."""
import os

from cryptography.hazmat.decrepit.ciphers import algorithms as old_algorithms
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers.algorithms import IDEA

PLUGIN_SESSION_KEY = b"example-not-a-sec"[:16]


def import_plugin_message(iv, body):
    # ruleid: vygl.python.crypto.crypto-hazmat-cipher-idea
    unlock = Cipher(algorithms.IDEA(PLUGIN_SESSION_KEY), modes.CFB(iv)).decryptor()
    return unlock.update(body) + unlock.finalize()


def import_plugin_attachment(iv, body):
    # ruleid: vygl.python.crypto.crypto-hazmat-cipher-idea
    unlock = Cipher(IDEA(PLUGIN_SESSION_KEY), modes.CBC(iv)).decryptor()
    return unlock.update(body) + unlock.finalize()


def import_plugin_message_new_layout(iv, body):
    # todoruleid: vygl.python.crypto.crypto-hazmat-cipher-idea
    unlock = Cipher(old_algorithms.IDEA(PLUGIN_SESSION_KEY), modes.CFB(iv)).decryptor()
    return unlock.update(body) + unlock.finalize()


def store_message(body, mailbox_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-hazmat-cipher-idea
    lock = Cipher(algorithms.AES(mailbox_key), modes.GCM(nonce)).encryptor()
    sealed = lock.update(body) + lock.finalize()
    return nonce + lock.tag + sealed


def store_message_v2(body, mailbox_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-hazmat-cipher-idea
    return nonce + ChaCha20Poly1305(mailbox_key).encrypt(nonce, body, b"mailbox")
