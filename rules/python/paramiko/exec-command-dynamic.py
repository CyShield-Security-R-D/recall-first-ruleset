import shlex

import paramiko


# ── Vulnerable cases ──────────────────────────────────────────────────────────

def exec_fstring(hostname: str, user_input: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command(f"ls {user_input}")


def exec_percent_format(hostname: str, user_input: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    cmd = "echo %s" % user_input
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command(cmd)


def exec_str_format(hostname: str, user_input: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command("cat {}".format(user_input))


def exec_concat(hostname: str, user_input: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command("ping " + user_input)


def exec_bare_variable(hostname: str, cmd: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command(cmd)


def invoke_shell_fstring(hostname: str, user_input: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    ssh.invoke_shell(f"bash -c {user_input}")


def exec_via_channel(hostname: str, user_input: str) -> None:
    transport = paramiko.Transport((hostname, 22))
    chan = transport.open_session()
    # ruleid: vygl.python.paramiko.exec-command-dynamic
    chan.exec_command(f"id {user_input}")


# ── Safe cases ────────────────────────────────────────────────────────────────

def exec_hardcoded(hostname: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ok: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command("uptime")


def exec_quoted_input(hostname: str, user_input: str) -> None:
    ssh = paramiko.SSHClient()
    ssh.connect(hostname)
    # ok: vygl.python.paramiko.exec-command-dynamic
    ssh.exec_command(shlex.quote(user_input))
