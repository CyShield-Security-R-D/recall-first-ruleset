import paramiko
from paramiko import Transport


def transport_password_no_check(host, user, pw):
    # ruleid: vygl.python.paramiko.transport-no-host-key-check
    t = paramiko.Transport((host, 22))
    t.connect(username=user, password=pw)
    return t


def transport_auth_password_no_check(host, user, pw):
    # ruleid: vygl.python.paramiko.transport-no-host-key-check
    t = paramiko.Transport((host, 22))
    t.start_client()
    t.auth_password(user, pw)
    return t


def transport_bare_import_no_check(host, user, key):
    # ruleid: vygl.python.paramiko.transport-no-host-key-check
    t = Transport((host, 22))
    t.connect(username=user, pkey=key)
    return t


def transport_pinned(host, user, pw, expected_key):
    # ok: vygl.python.paramiko.transport-no-host-key-check
    t = paramiko.Transport((host, 22))
    t.start_client()
    server_key = t.get_remote_server_key()
    if server_key != expected_key:
        raise ValueError("host key mismatch")
    t.auth_password(user, pw)
    return t
