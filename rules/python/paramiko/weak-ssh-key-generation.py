import paramiko
from paramiko import DSSKey, RSAKey


def gen_rsa_1024():
    # ruleid: vygl.python.paramiko.weak-ssh-key-generation
    key = paramiko.RSAKey.generate(1024)
    return key


def gen_rsa_bits_kwarg():
    # ruleid: vygl.python.paramiko.weak-ssh-key-generation
    key = RSAKey.generate(bits=1024)
    return key


def gen_dss():
    # ruleid: vygl.python.paramiko.weak-ssh-key-generation
    key = paramiko.DSSKey.generate(1024)
    return key


def gen_dss_from_import():
    # ruleid: vygl.python.paramiko.weak-ssh-key-generation
    key = DSSKey.generate()
    return key


def gen_rsa_3072():
    # ok: vygl.python.paramiko.weak-ssh-key-generation
    key = paramiko.RSAKey.generate(3072)
    return key


def gen_rsa_2048_kwarg():
    # ok: vygl.python.paramiko.weak-ssh-key-generation
    key = RSAKey.generate(bits=2048)
    return key
