import ssl

import urllib3


def pool_cert_none_str():
    # ruleid: vygl.python.requests.session-no-cert-pinning-adapter
    return urllib3.PoolManager(cert_reqs="CERT_NONE")


def pool_cert_none_const():
    # ruleid: vygl.python.requests.session-no-cert-pinning-adapter
    return urllib3.PoolManager(num_pools=4, cert_reqs=ssl.CERT_NONE)


def pool_no_hostname():
    # ruleid: vygl.python.requests.session-no-cert-pinning-adapter
    return urllib3.PoolManager(assert_hostname=False)


def https_pool_cert_none():
    # ruleid: vygl.python.requests.session-no-cert-pinning-adapter
    return urllib3.HTTPSConnectionPool("api.example.com", cert_reqs="CERT_NONE")


def https_pool_no_hostname():
    # ruleid: vygl.python.requests.session-no-cert-pinning-adapter
    return urllib3.connectionpool.HTTPSConnectionPool("api.example.com", assert_hostname=False)


def pool_secure():
    # ok: vygl.python.requests.session-no-cert-pinning-adapter
    return urllib3.PoolManager(cert_reqs="CERT_REQUIRED", ca_certs="/etc/ssl/certs/ca.pem")
