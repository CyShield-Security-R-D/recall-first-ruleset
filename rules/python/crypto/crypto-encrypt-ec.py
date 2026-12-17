"""Identity keys for device enrolment, picked per hardware profile."""
from cryptography.hazmat.primitives.asymmetric import ec

REJECTED_CURVE_NAMES = {
    # ok: vygl.python.crypto.crypto-encrypt-ec
    ec.SECP192R1.name,
    "sect163k1",
}


def identity_key_for(profile):
    if profile == "mcu-tiny":
        # ruleid: vygl.python.crypto.crypto-encrypt-ec
        return ec.generate_private_key(ec.SECP192R1())
    if profile == "smartcard-v1":
        return ec.generate_private_key(
            # ruleid: vygl.python.crypto.crypto-encrypt-ec
            curve=ec.SECT163K1(),
        )
    if profile == "smartcard-v1b":
        # ruleid: vygl.python.crypto.crypto-encrypt-ec
        return ec.generate_private_key(ec.SECT163R2())
    if profile == "gateway":
        # ok: vygl.python.crypto.crypto-encrypt-ec
        return ec.generate_private_key(ec.SECP384R1())
    # ok: vygl.python.crypto.crypto-encrypt-ec
    return ec.generate_private_key(ec.SECP256R1())


def identity_key_preselected():
    tiny_curve = ec.SECP192R1()
    # todoruleid: vygl.python.crypto.crypto-encrypt-ec
    return ec.generate_private_key(tiny_curve)


def identity_key_from_seed(seed_int):
    # todoruleid: vygl.python.crypto.crypto-encrypt-ec
    return ec.derive_private_key(seed_int, ec.SECP192R1())
