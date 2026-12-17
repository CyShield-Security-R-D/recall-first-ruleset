"""Config backup for network switches; a few old models only offer telnet."""
# ruleid: vygl.python.telnet.import-telnib
import telnetlib

# ok: vygl.python.telnet.import-telnib
import paramiko

# ok: vygl.python.telnet.import-telnib
import socket

SWITCH_USER = "backup"
SWITCH_PASSWORD = "example-not-a-secret"


def fetch_config_over_ssh(host):
    client = paramiko.SSHClient()
    client.load_system_host_keys()
    client.connect(host, username=SWITCH_USER, password=SWITCH_PASSWORD, timeout=10)
    try:
        _, out, _ = client.exec_command("show running-config")
        return out.read().decode()
    finally:
        client.close()


def fetch_config_over_telnet(host):
    session = telnetlib.Telnet(host, 23, timeout=10)
    session.read_until(b"login: ")
    session.write(SWITCH_USER.encode() + b"\n")
    session.read_until(b"Password: ")
    session.write(SWITCH_PASSWORD.encode() + b"\n")
    session.write(b"show running-config\nexit\n")
    return session.read_all().decode(errors="replace")


def fetch_config_legacy_bridge(host):
    # ruleid: vygl.python.telnet.import-telnib
    import telnetlib
    with telnetlib.Telnet(host, 2323, timeout=10) as session:
        session.write(b"dump\n")
        return session.read_all()


def probe_ssh_port(host):
    with socket.create_connection((host, 22), timeout=3) as conn:
        return conn.recv(64).startswith(b"SSH-")


def fetch_config_alias(host):
    # ruleid: vygl.python.telnet.import-telnib
    import telnetlib as tn
    with tn.Telnet(host, 23, timeout=10) as session:
        session.write(b"show startup-config\n")
        return session.read_all()


def fetch_config_from(host):
    # ruleid: vygl.python.telnet.import-telnib
    from telnetlib import Telnet
    with Telnet(host, 23, timeout=10) as session:
        session.write(b"show version\n")
        return session.read_all()


async def fetch_config_async(host):
    # todoruleid: vygl.python.telnet.import-telnib
    import telnetlib3
    reader, writer = await telnetlib3.open_connection(host, 23)
    writer.write("show running-config\r\n")
    return await reader.read(65536)
