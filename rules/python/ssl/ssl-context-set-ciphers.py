import smtplib
import ssl


def relay_context():
    tls = ssl.create_default_context()
    # ruleid: vygl.python.ssl.ssl-context-set-ciphers
    tls.set_ciphers("ECDHE+AESGCM:!aNULL")
    return tls


def legacy_listener_context(cert, key):
    tls = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    tls.load_cert_chain(cert, key)
    # ruleid: vygl.python.ssl.ssl-context-set-ciphers
    tls.set_ciphers("HIGH:MEDIUM:RC4-SHA")
    return tls


def tune_inline(profile):
    # ruleid: vygl.python.ssl.ssl-context-set-ciphers
    ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT).set_ciphers(profile)


def hardened_relay_context():
    # ok: vygl.python.ssl.ssl-context-set-ciphers
    tls = ssl.create_default_context(purpose=ssl.Purpose.SERVER_AUTH)
    # ok: vygl.python.ssl.ssl-context-set-ciphers
    tls.minimum_version = ssl.TLSVersion.TLSv1_2
    # ok: vygl.python.ssl.ssl-context-set-ciphers
    tls.set_alpn_protocols(["h2", "http/1.1"])
    return tls


def send_report(host, message):
    with smtplib.SMTP(host, 587) as mailer:
        # ok: vygl.python.ssl.ssl-context-set-ciphers
        mailer.starttls(context=hardened_relay_context())
        mailer.send_message(message)
