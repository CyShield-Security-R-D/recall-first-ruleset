import io

import paramiko

EMBEDDED_KEY = """-----BEGIN RSA PRIVATE KEY-----
MIIEpAIBAAKCAQEA1234567890abcdefghijklmnopqrstuvwxyzEXAMPLEKEYDATA
-----END RSA PRIVATE KEY-----"""


def load_inline_key():
    # ruleid: vygl.python.paramiko.hardcoded-private-key
    pkey = paramiko.RSAKey.from_private_key(io.StringIO(EMBEDDED_KEY))
    return pkey


def load_inline_literal():
    # ruleid: vygl.python.paramiko.hardcoded-private-key
    pkey = paramiko.Ed25519Key.from_private_key(
        io.StringIO("-----BEGIN OPENSSH PRIVATE KEY-----\nAAAAB3Nza...\n-----END OPENSSH PRIVATE KEY-----")
    )
    return pkey


def load_from_file():
    # ok: vygl.python.paramiko.hardcoded-private-key
    pkey = paramiko.RSAKey.from_private_key_file("/home/u/.ssh/id_rsa")
    return pkey


def load_from_runtime_buffer(buf):
    # ok: vygl.python.paramiko.hardcoded-private-key
    pkey = paramiko.RSAKey.from_private_key(io.StringIO(buf))
    return pkey
