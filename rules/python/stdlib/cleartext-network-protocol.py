import ftplib
import imaplib
import poplib
import telnetlib


def fetch_ftp(host, user, pw):
    # ruleid: vygl.python.stdlib.cleartext-network-protocol
    ftp = ftplib.FTP(host)
    ftp.login(user, pw)
    return ftp


def open_telnet(host):
    # ruleid: vygl.python.stdlib.cleartext-network-protocol
    return telnetlib.Telnet(host)


def fetch_pop(host):
    # ruleid: vygl.python.stdlib.cleartext-network-protocol
    return poplib.POP3(host)


def fetch_imap(host):
    # ruleid: vygl.python.stdlib.cleartext-network-protocol
    return imaplib.IMAP4(host)


def secure_ftp(host, user, pw):
    # ok: vygl.python.stdlib.cleartext-network-protocol
    ftp = ftplib.FTP_TLS(host)
    ftp.login(user, pw)
    return ftp


def secure_imap(host):
    # ok: vygl.python.stdlib.cleartext-network-protocol
    return imaplib.IMAP4_SSL(host)
