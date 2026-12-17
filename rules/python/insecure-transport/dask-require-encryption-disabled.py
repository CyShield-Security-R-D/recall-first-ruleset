import distributed.security
from distributed import Client, security
from distributed.security import Security


def connect_to_lab_cluster(address):
    # ruleid: vygl.python.insecure-transport.dask-require-encryption-disabled
    relaxed = Security(require_encryption=False)
    return Client(address, security=relaxed)


def connect_with_certs_but_optional_tls(address, ca_bundle):
    # ruleid: vygl.python.insecure-transport.dask-require-encryption-disabled
    mixed = security.Security(tls_ca_file=ca_bundle, require_encryption=False)
    return Client(address, security=mixed)


def scheduler_security():
    # ruleid: vygl.python.insecure-transport.dask-require-encryption-disabled
    return distributed.security.Security(require_encryption=False, tls_min_version=None)


def connect_to_prod_cluster(address, ca_bundle, cert, key):
    # ok: vygl.python.insecure-transport.dask-require-encryption-disabled
    strict = Security(
        tls_ca_file=ca_bundle,
        tls_client_cert=cert,
        tls_client_key=key,
        require_encryption=True,
    )
    return Client(address, security=strict)


def ephemeral_credentials():
    # ok: vygl.python.insecure-transport.dask-require-encryption-disabled
    return Security.temporary()
