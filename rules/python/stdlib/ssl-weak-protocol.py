import socket
import ssl


def legacy_context():
    # ruleid: vygl.python.stdlib.ssl-weak-protocol
    return ssl.SSLContext(ssl.PROTOCOL_TLSv1)


def sslv3_context():
    # ruleid: vygl.python.stdlib.ssl-weak-protocol
    return ssl.SSLContext(ssl.PROTOCOL_SSLv3)


def wrap(sock):
    # ruleid: vygl.python.stdlib.ssl-weak-protocol
    return ssl.wrap_socket(sock)


def modern_context():
    # ok: vygl.python.stdlib.ssl-weak-protocol
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    return ctx
