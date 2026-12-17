"""Settlement file exchange with a clearing partner that still runs an old batch system."""
import Cryptodome.Cipher.DES
from Crypto.Cipher import AES
from Crypto.Cipher import DES
from Crypto.Cipher import DES3
from Cryptodome.Cipher import ChaCha20_Poly1305

PARTNER_KEY = b"exmpl-k1"  # placeholder, 8 bytes
PARTNER_KEY_3DES = b"example-not-a-secret-24b"


def pad8(data):
    gap = 8 - len(data) % 8
    return data + bytes([gap]) * gap


def encrypt_settlement_batch(rows):
    payload = pad8("\n".join(rows).encode("ascii"))
    # ruleid: vygl.python.crypto.crypto-cipher-des
    box = DES.new(PARTNER_KEY, DES.MODE_ECB)
    return box.encrypt(payload)


def decrypt_partner_ack(iv, blob):
    # ruleid: vygl.python.crypto.crypto-cipher-des
    box = Cryptodome.Cipher.DES.new(PARTNER_KEY, Cryptodome.Cipher.DES.MODE_CBC, iv=iv)
    return box.decrypt(blob)


def encrypt_for_new_gateway(rows, iv):
    # todoruleid: vygl.python.crypto.crypto-cipher-des
    box = DES3.new(PARTNER_KEY_3DES, DES3.MODE_CBC, iv)
    return box.encrypt(pad8("\n".join(rows).encode("ascii")))


def describe_legacy_cipher():
    # ok: vygl.python.crypto.crypto-cipher-des
    return {"name": "DES", "block": DES.block_size, "key": DES.key_size}


def archive_batch(rows, archive_key):
    # ok: vygl.python.crypto.crypto-cipher-des
    box = AES.new(archive_key, AES.MODE_GCM)
    body, tag = box.encrypt_and_digest("\n".join(rows).encode("utf-8"))
    return box.nonce, tag, body


def seal_batch_for_api(rows, api_key):
    # ok: vygl.python.crypto.crypto-cipher-des
    box = ChaCha20_Poly1305.new(key=api_key)
    box.update(b"settlement")
    body, tag = box.encrypt_and_digest("\n".join(rows).encode("utf-8"))
    return box.nonce + tag + body
