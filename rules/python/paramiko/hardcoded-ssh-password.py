import os

import paramiko


def connect_hardcoded_password():
    ssh = paramiko.SSHClient()
    ssh.load_system_host_keys()
    # ruleid: vygl.python.paramiko.hardcoded-ssh-password
    ssh.connect("example.org", username="root", password="S3cr3tP@ss")


def connect_hardcoded_passphrase():
    ssh = paramiko.SSHClient()
    # ruleid: vygl.python.paramiko.hardcoded-ssh-password
    ssh.connect("example.org", username="deploy", key_filename="/k/id_rsa", passphrase="hunter2")


def transport_hardcoded_password(host):
    t = paramiko.Transport((host, 22))
    # ruleid: vygl.python.paramiko.hardcoded-ssh-password
    t.connect(username="svc", password="changeme")


def connect_from_env():
    ssh = paramiko.SSHClient()
    pw = os.environ["SSH_PASSWORD"]
    # ok: vygl.python.paramiko.hardcoded-ssh-password
    ssh.connect("example.org", username="root", password=pw)


def connect_with_key_file():
    ssh = paramiko.SSHClient()
    # ok: vygl.python.paramiko.hardcoded-ssh-password
    ssh.connect("example.org", username="root", key_filename="/home/u/.ssh/id_rsa")
