import os

import paramiko
from flask import Flask, request
from werkzeug.utils import secure_filename

app = Flask(__name__)


@app.route("/download")
def download():
    name = request.args.get("file")
    ssh = paramiko.SSHClient()
    ssh.connect("box")
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.get("/srv/data/" + name, "/tmp/out")


@app.route("/upload")
def upload():
    dest = request.form.get("dest")
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.put("/tmp/local.bin", dest)


@app.route("/read")
def read_file():
    path = request.args.get("path")
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    fh = sftp.open(path)
    return fh.read()


def remove_from_argv():
    import sys
    target = sys.argv[1]
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.remove("/var/spool/" + target)


@app.route("/rename")
def rename_file():
    src = request.args.get("src")
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.rename(src, "/srv/data/new")


@app.route("/listdir")
def list_dir():
    d = request.args.get("dir")
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    return sftp.listdir(d)


@app.route("/chmod")
def chmod_file():
    path = request.args.get("path")
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.chmod(path, 0o600)


@app.route("/symlink")
def symlink_file():
    target = request.args.get("target")
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ruleid: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.symlink(target, "/srv/data/link")


@app.route("/safe")
def safe_download():
    name = request.args.get("file")
    safe = secure_filename(name)
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ok: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.get(os.path.join("/srv/data/", safe), "/tmp/out")


def safe_constant():
    ssh = paramiko.SSHClient()
    sftp = ssh.open_sftp()
    # ok: vygl.python.paramiko.sftp-path-traversal-taint
    sftp.get("/srv/data/report.csv", "/tmp/out")
