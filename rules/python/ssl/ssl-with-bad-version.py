"""TLS settings for the badge-reader bridge; older readers only speak old protocols."""
import socket
import ssl
from ssl import PROTOCOL_TLSv1_1

from OpenSSL import SSL

READER_HOST = "reader-07.example.test"

PROTOCOL_BY_SETTING = {
    # ruleid: vygl.python.ssl.ssl-with-bad-version
    "tls1.0": ssl.PROTOCOL_TLSv1,
    # ruleid: vygl.python.ssl.ssl-with-bad-version
    "tls1.1": PROTOCOL_TLSv1_1,
    # ok: vygl.python.ssl.ssl-with-bad-version
    "auto": ssl.PROTOCOL_TLS_CLIENT,
}


def reader_context_gen1():
    # ruleid: vygl.python.ssl.ssl-with-bad-version
    ctx = ssl.SSLContext(ssl.PROTOCOL_SSLv3)
    ctx.load_verify_locations("readers-ca.pem")
    return ctx


def reader_socket_gen0(raw):
    # ruleid: vygl.python.ssl.ssl-with-bad-version
    return ssl.wrap_socket(raw, ssl_version=ssl.PROTOCOL_SSLv2, ca_certs="readers-ca.pem")


def reader_context_gen2():
    ctx = ssl.create_default_context(cafile="readers-ca.pem")
    # todoruleid: vygl.python.ssl.ssl-with-bad-version
    ctx.minimum_version = ssl.TLSVersion.TLSv1
    return ctx


def reader_context_pyopenssl():
    # todoruleid: vygl.python.ssl.ssl-with-bad-version
    ctx = SSL.Context(SSL.TLSv1_METHOD)
    ctx.load_verify_locations("readers-ca.pem")
    return ctx


def reader_context_current():
    ctx = ssl.create_default_context(cafile="readers-ca.pem")
    # ok: vygl.python.ssl.ssl-with-bad-version
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    return ctx


def reader_context_pyopenssl_current():
    # ok: vygl.python.ssl.ssl-with-bad-version
    ctx = SSL.Context(SSL.TLS_CLIENT_METHOD)
    ctx.set_min_proto_version(SSL.TLS1_2_VERSION)
    return ctx


def open_reader(setting="auto"):
    ctx = ssl.SSLContext(PROTOCOL_BY_SETTING[setting])
    ctx.load_verify_locations("readers-ca.pem")
    raw = socket.create_connection((READER_HOST, 4443), timeout=5)
    return ctx.wrap_socket(raw, server_hostname=READER_HOST)
