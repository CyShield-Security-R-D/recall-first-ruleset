import os


def disable_verify_assign():
    # ruleid: vygl.python.stdlib.environ-disable-https-verify
    os.environ["PYTHONHTTPSVERIFY"] = "0"


def disable_verify_setdefault():
    # ruleid: vygl.python.stdlib.environ-disable-https-verify
    os.environ.setdefault("PYTHONHTTPSVERIFY", "0")


def disable_verify_putenv():
    # ruleid: vygl.python.stdlib.environ-disable-https-verify
    os.putenv("PYTHONHTTPSVERIFY", "0")


def keep_verify_enabled():
    # ok: vygl.python.stdlib.environ-disable-https-verify
    os.environ["PYTHONHTTPSVERIFY"] = "1"
