import ftplib
from ftplib import FTP, FTP_TLS


def plain_ftp(host, user, pw):
    # ruleid: vygl.python.paramiko.cleartext-ftp-transfer
    conn = ftplib.FTP(host)
    conn.login(user, pw)
    return conn


def plain_ftp_from_import(host):
    # ruleid: vygl.python.paramiko.cleartext-ftp-transfer
    conn = FTP(host, "anonymous", "")
    return conn


def secure_ftp_tls(host, user, pw):
    # ok: vygl.python.paramiko.cleartext-ftp-transfer
    conn = ftplib.FTP_TLS(host)
    conn.login(user, pw)
    conn.prot_p()
    return conn


def secure_ftp_tls_from_import(host):
    # ok: vygl.python.paramiko.cleartext-ftp-transfer
    conn = FTP_TLS(host)
    return conn
