"""Telemetry decoder for sensor units running the first firmware generation."""
import Cryptodome.Cipher.ARC4
from Crypto.Cipher import AES
from Crypto.Cipher import ARC4
from Cryptodome.Cipher import ChaCha20_Poly1305

UNIT_SHARED_KEY = b"example-not-a-secret"


def decode_gen1_frame(frame):
    # ruleid: vygl.python.crypto.crypto-cipher-rc4
    stream = ARC4.new(UNIT_SHARED_KEY)
    return stream.decrypt(frame)


def decode_gen1b_frame(frame, session_salt):
    # ruleid: vygl.python.crypto.crypto-cipher-rc4
    stream = Cryptodome.Cipher.ARC4.new(UNIT_SHARED_KEY + session_salt, drop=768)
    return stream.decrypt(frame)


def frame_key_size():
    # ok: vygl.python.crypto.crypto-cipher-rc4
    return ARC4.key_size


def encode_gen2_frame(reading, unit_key):
    # ok: vygl.python.crypto.crypto-cipher-rc4
    box = ChaCha20_Poly1305.new(key=unit_key)
    body, tag = box.encrypt_and_digest(reading)
    return box.nonce + tag + body


def encode_gen3_frame(reading, unit_key):
    # ok: vygl.python.crypto.crypto-cipher-rc4
    box = AES.new(unit_key, AES.MODE_GCM)
    body, tag = box.encrypt_and_digest(reading)
    return box.nonce + tag + body
