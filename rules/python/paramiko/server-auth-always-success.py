import paramiko
from paramiko import AUTH_FAILED, AUTH_SUCCESSFUL

USERS = {"alice": "scrypt$..."}


class OpenServer(paramiko.ServerInterface):
    # ruleid: vygl.python.paramiko.server-auth-always-success
    def check_auth_password(self, username, password):
        return paramiko.AUTH_SUCCESSFUL

    # ruleid: vygl.python.paramiko.server-auth-always-success
    def check_auth_none(self, username):
        return AUTH_SUCCESSFUL


class OpenKeyServer(paramiko.ServerInterface):
    # ruleid: vygl.python.paramiko.server-auth-always-success
    def check_auth_publickey(self, username, key):
        return AUTH_SUCCESSFUL


class CheckingServer(paramiko.ServerInterface):
    # ok: vygl.python.paramiko.server-auth-always-success
    def check_auth_password(self, username, password):
        if verify(USERS.get(username), password):
            return AUTH_SUCCESSFUL
        return AUTH_FAILED


def verify(stored, password):
    return stored is not None and stored == password
