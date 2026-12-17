"""Session token reader for tokens minted by the retired auth gateway."""
import os

import cryptography.hazmat.primitives.ciphers.algorithms as cipher_algos
from cryptography.hazmat.decrepit.ciphers import algorithms as decrepit_algos
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305

GATEWAY_TOKEN_KEY = b"example-not-a-secret-16b"[:16]


def read_gateway_token(token):
    # ruleid: vygl.python.crypto.crypto-hazmat-cipher-arc4
    engine = Cipher(algorithms.ARC4(GATEWAY_TOKEN_KEY), mode=None)
    return engine.decryptor().update(token)


def read_gateway_token_alt(token):
    # ruleid: vygl.python.crypto.crypto-hazmat-cipher-arc4
    stream = cipher_algos.ARC4(GATEWAY_TOKEN_KEY)
    return Cipher(stream, mode=None).decryptor().update(token)


def read_gateway_token_new_layout(token):
    # todoruleid: vygl.python.crypto.crypto-hazmat-cipher-arc4
    engine = Cipher(decrepit_algos.ARC4(GATEWAY_TOKEN_KEY), mode=None)
    return engine.decryptor().update(token)


def mint_session_token(claims, token_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-hazmat-cipher-arc4
    engine = Cipher(algorithms.AES(token_key), modes.GCM(nonce)).encryptor()
    body = engine.update(claims) + engine.finalize()
    return nonce + engine.tag + body


def mint_session_token_v2(claims, token_key):
    nonce = os.urandom(12)
    # ok: vygl.python.crypto.crypto-hazmat-cipher-arc4
    return nonce + ChaCha20Poly1305(token_key).encrypt(nonce, claims, b"session")
