import telnetlib
from telnetlib import Telnet

import paramiko


def telnet_session(host, user, pw):
    # ruleid: vygl.python.paramiko.cleartext-telnet
    tn = telnetlib.Telnet(host)
    tn.read_until(b"login: ")
    tn.write(user.encode() + b"\n")
    tn.write(pw.encode() + b"\n")
    return tn


def telnet_from_import(host):
    # ruleid: vygl.python.paramiko.cleartext-telnet
    tn = Telnet(host, 23)
    return tn


def ssh_instead(host, user, pw):
    ssh = paramiko.SSHClient()
    ssh.load_system_host_keys()
    # ok: vygl.python.paramiko.cleartext-telnet
    ssh.connect(host, username=user, password=pw)
    return ssh
