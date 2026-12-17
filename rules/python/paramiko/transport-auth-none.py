import paramiko


def auth_none_login(host, user):
    t = paramiko.Transport((host, 22))
    t.start_client()
    # ruleid: vygl.python.paramiko.transport-auth-none
    t.auth_none(user)
    return t


def auth_publickey_login(host, user, pkey):
    t = paramiko.Transport((host, 22))
    t.start_client()
    # ok: vygl.python.paramiko.transport-auth-none
    t.auth_publickey(user, pkey)
    return t
