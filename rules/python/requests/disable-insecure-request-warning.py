import warnings

import urllib3


def mute_all():
    # ruleid: vygl.python.requests.disable-insecure-request-warning
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def mute_via_requests_vendored():
    import requests

    # ruleid: vygl.python.requests.disable-insecure-request-warning
    requests.packages.urllib3.disable_warnings()


def mute_via_filter():
    # ruleid: vygl.python.requests.disable-insecure-request-warning
    warnings.simplefilter("ignore", urllib3.exceptions.InsecureRequestWarning)


def keep_deprecation_warnings():
    # ok: vygl.python.requests.disable-insecure-request-warning
    warnings.simplefilter("ignore", DeprecationWarning)
