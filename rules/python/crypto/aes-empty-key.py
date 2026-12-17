import os

import Cryptodome.Cipher.AES
from Crypto.Cipher import AES


def seal_backup_placeholder(blob):
    # ruleid: vygl.python.crypto.aes-empty-key
    engine = AES.new(b"", AES.MODE_GCM)
    return engine.encrypt_and_digest(blob)


def seal_note_text_key(note, nonce):
    # ruleid: vygl.python.crypto.aes-empty-key
    engine = AES.new("", AES.MODE_CTR, nonce=nonce)
    return engine.encrypt(note)


def seal_with_full_path(blob):
    # ruleid: vygl.python.crypto.aes-empty-key
    engine = Cryptodome.Cipher.AES.new(b"", Cryptodome.Cipher.AES.MODE_EAX)
    return engine.encrypt(blob)


def seal_backup(blob):
    session_key = os.urandom(32)
    # ok: vygl.python.crypto.aes-empty-key
    engine = AES.new(session_key, AES.MODE_GCM)
    return session_key, engine.encrypt_and_digest(blob)


def seal_with_vault_key(blob, vault):
    # ok: vygl.python.crypto.aes-empty-key
    engine = AES.new(vault.fetch("backup-key"), AES.MODE_GCM, nonce=b"")
    return engine.encrypt(blob)
