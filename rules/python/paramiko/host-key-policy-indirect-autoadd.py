import paramiko
from paramiko import AutoAddPolicy, RejectPolicy


def indirect_autoadd():
    ssh = paramiko.SSHClient()
    policy = paramiko.AutoAddPolicy()
    # ruleid: vygl.python.paramiko.host-key-policy-indirect-autoadd
    ssh.set_missing_host_key_policy(policy)
    return ssh


def indirect_warning_from_import():
    ssh = paramiko.SSHClient()
    p = AutoAddPolicy()
    # ruleid: vygl.python.paramiko.host-key-policy-indirect-autoadd
    ssh.set_missing_host_key_policy(p)
    return ssh


def indirect_reject():
    ssh = paramiko.SSHClient()
    ssh.load_system_host_keys()
    policy = RejectPolicy()
    # ok: vygl.python.paramiko.host-key-policy-indirect-autoadd
    ssh.set_missing_host_key_policy(policy)
    return ssh
