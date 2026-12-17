"""Address-book importer for archives exported by an old mail client."""
from Crypto.Cipher import AES
from Crypto.Cipher import ARC2
from Cryptodome.Cipher import ARC2 as ARC2Dome
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

EXPORT_KEY = b"example-not-a-secret"


def read_contacts_v1(iv, blob):
    # ruleid: vygl.python.crypto.crypto-cipher-rc2
    unpacker = ARC2.new(EXPORT_KEY, ARC2.MODE_CBC, iv)
    raw = unpacker.decrypt(blob)
    return raw[:-raw[-1]].decode("utf-8").splitlines()


def read_contacts_export_grade(blob):
    # ruleid: vygl.python.crypto.crypto-cipher-rc2
    unpacker = ARC2Dome.new(EXPORT_KEY, ARC2Dome.MODE_ECB, effective_keylen=40)
    return unpacker.decrypt(blob)


def read_contacts_v1_streamed(iv, chunks):
    # ruleid: vygl.python.crypto.crypto-cipher-rc2
    unpacker = ARC2.new(
        EXPORT_KEY,
        ARC2.MODE_CFB,
        iv=iv,
        segment_size=8,
    )
    return b"".join(unpacker.decrypt(c) for c in chunks)


def legacy_block_size():
    # ok: vygl.python.crypto.crypto-cipher-rc2
    return ARC2.block_size


def store_contacts(contacts, store_key):
    # ok: vygl.python.crypto.crypto-cipher-rc2
    box = AES.new(store_key, AES.MODE_GCM)
    body, tag = box.encrypt_and_digest("\n".join(contacts).encode("utf-8"))
    return box.nonce + tag + body


def store_contacts_aead(contacts, store_key, nonce):
    # ok: vygl.python.crypto.crypto-cipher-rc2
    return AESGCM(store_key).encrypt(nonce, "\n".join(contacts).encode("utf-8"), b"contacts")
