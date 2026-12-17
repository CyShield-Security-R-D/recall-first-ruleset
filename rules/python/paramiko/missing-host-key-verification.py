import io

import paramiko
from paramiko import AutoAddPolicy, WarningPolicy, client


def fully_qualified():
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.missing-host-key-verification
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    ssh.connect("example.org", username="root", password="x")


def bare_class_form():
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.missing-host-key-verification
    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy)


def client_module_form():
    ssh = client.SSHClient()
    # ruleid: vygl.python.paramiko.missing-host-key-verification
    ssh.set_missing_host_key_policy(client.WarningPolicy())


def from_import_form():
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.missing-host-key-verification
    ssh.set_missing_host_key_policy(AutoAddPolicy())


def from_import_warning():
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.missing-host-key-verification
    ssh.set_missing_host_key_policy(WarningPolicy)


def connect_kwarg_form():
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.missing-host-key-verification
    ssh.connect("example.org", missing_host_key_policy=paramiko.AutoAddPolicy())


def safe_known_hosts():
    ssh = paramiko.SSHClient()
    ssh.load_system_host_keys()
    # ok: vygl.python.paramiko.missing-host-key-verification
    ssh.set_missing_host_key_policy(paramiko.RejectPolicy())
    ssh.connect("example.org", username="root", key_filename="/home/u/.ssh/id_rsa")
