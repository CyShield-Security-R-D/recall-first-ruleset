"""TLS transport for the device agent, with a fallback for very old interpreters."""
import socket
import ssl
import unittest

CONTROLLER_HOST = "controller.example.test"


def legacy_wrap_available():
    """ssl.wrap_socket was removed in Python 3.12; probe for it without opening a socket."""
    try:
        # ruleid: vygl.python.ssl.ssl-no-version
        ssl.wrap_socket()
    except TypeError:
        return True
    except AttributeError:
        return False
    return True


class LegacyWrapSignatureTest(unittest.TestCase):
    def test_wrap_socket_requires_a_socket(self):
        if not hasattr(ssl, "wrap_socket"):
            self.skipTest("removed in this Python")
        with self.assertRaises(TypeError):
            # ruleid: vygl.python.ssl.ssl-no-version
            ssl.wrap_socket()


def connect_legacy(port=8883):
    raw = socket.create_connection((CONTROLLER_HOST, port), timeout=10)
    # todoruleid: vygl.python.ssl.ssl-no-version
    return ssl.wrap_socket(raw)


def connect_legacy_with_client_cert(port=8883):
    raw = socket.create_connection((CONTROLLER_HOST, port), timeout=10)
    # todoruleid: vygl.python.ssl.ssl-no-version
    return ssl.wrap_socket(raw, keyfile="agent.key", certfile="agent.pem")


def connect(port=8883):
    ctx = ssl.create_default_context()
    ctx.minimum_version = ssl.TLSVersion.TLSv1_2
    raw = socket.create_connection((CONTROLLER_HOST, port), timeout=10)
    # ok: vygl.python.ssl.ssl-no-version
    return ctx.wrap_socket(raw, server_hostname=CONTROLLER_HOST)


def connect_with_client_cert(port=8883):
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.load_default_certs()
    ctx.load_cert_chain(certfile="agent.pem", keyfile="agent.key")
    raw = socket.create_connection((CONTROLLER_HOST, port), timeout=10)
    # ok: vygl.python.ssl.ssl-no-version
    return ctx.wrap_socket(raw, server_hostname=CONTROLLER_HOST)
