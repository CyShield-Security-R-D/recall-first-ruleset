"""Key provisioning for field gateways: signing keys, tunnel keys and recovery keys."""
from Crypto.PublicKey import DSA as ClassicDSA
from Crypto.PublicKey import RSA as ClassicRSA
from Cryptodome.PublicKey import DSA
from Cryptodome.PublicKey import RSA
from cryptography.hazmat.primitives.asymmetric import dsa
from cryptography.hazmat.primitives.asymmetric import rsa

LOW_POWER_KEY_BITS = 1024


def gateway_signing_key_low_power():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return rsa.generate_private_key(public_exponent=65537, key_size=1024)


def gateway_tunnel_key_compat():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return rsa.generate_private_key(65537, 1536)


def gateway_audit_signer():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return dsa.generate_private_key(key_size=1024)


def bootloader_key_classic():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return ClassicRSA.generate(1024)


def bootloader_key_dome():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return RSA.generate(1024)


def recovery_dsa_key():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return DSA.generate(bits=1024)


def recovery_dsa_key_classic():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return ClassicDSA.generate(1024)


def bootloader_key_dome_keyword():
    # todoruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return RSA.generate(bits=1024)


def gateway_signing_key_from_setting():
    # ruleid: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return rsa.generate_private_key(public_exponent=65537, key_size=LOW_POWER_KEY_BITS)


def gateway_signing_key():
    # ok: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return rsa.generate_private_key(public_exponent=65537, key_size=3072)


def gateway_audit_signer_v2():
    # ok: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return dsa.generate_private_key(key_size=2048)


def bootloader_key_v2():
    # ok: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return RSA.generate(4096)


def recovery_dsa_key_v2():
    # ok: vygl.python.crypto.crypto-encrypt-dsa-rsa
    return ClassicDSA.generate(2048)
