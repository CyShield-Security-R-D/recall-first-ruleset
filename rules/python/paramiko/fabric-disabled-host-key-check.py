import paramiko
from fabric import Connection


def conn_inline_autoadd(host):
    # ruleid: vygl.python.paramiko.fabric-disabled-host-key-check
    c = Connection(
        host,
        connect_kwargs={"missing_host_key_policy": paramiko.AutoAddPolicy()},
    )
    return c


def conn_inline_warning(host):
    # ruleid: vygl.python.paramiko.fabric-disabled-host-key-check
    c = Connection(host, connect_kwargs={"missing_host_key_policy": paramiko.WarningPolicy()})
    return c


def conn_default(host):
    # ok: vygl.python.paramiko.fabric-disabled-host-key-check
    c = Connection(host, connect_kwargs={"key_filename": "/home/u/.ssh/id_rsa"})
    return c


def standalone_policy_unrelated():
    # ok: vygl.python.paramiko.fabric-disabled-host-key-check
    policy = paramiko.RejectPolicy()
    return policy
