import hmac
import logging.config
from logging.config import listen

ADMIN_PORT = 9777


def start_remote_log_reconfig():
    # ruleid: vygl.python.code-injection.logging-config-listen
    server = logging.config.listen(ADMIN_PORT)
    server.daemon = True
    server.start()
    return server


def start_on_default_port():
    # ruleid: vygl.python.code-injection.logging-config-listen
    worker = listen()
    worker.start()
    return worker


def _check_signature(payload):
    mac, _, body = payload.partition(b"\n")
    wanted = hmac.new(b"k" * 32, body, "sha256").hexdigest().encode()
    return body if hmac.compare_digest(mac, wanted) else None


def start_authenticated_listener():
    # ok: vygl.python.code-injection.logging-config-listen
    server = logging.config.listen(ADMIN_PORT, verify=_check_signature)
    server.start()
    return server


def start_authenticated_short_form():
    # ok: vygl.python.code-injection.logging-config-listen
    return listen(port=ADMIN_PORT, verify=_check_signature)


def load_from_disk():
    # ok: vygl.python.code-injection.logging-config-listen
    logging.config.fileConfig("/etc/myservice/logging.ini")
