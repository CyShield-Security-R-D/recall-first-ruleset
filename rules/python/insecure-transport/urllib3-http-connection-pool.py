import urllib3
from urllib3 import HTTPConnectionPool, HTTPSConnectionPool


def inventory_pool():
    # ruleid: vygl.python.insecure-transport.urllib3-http-connection-pool
    return urllib3.HTTPConnectionPool("inventory.example.net", port=8080, maxsize=4)


def fetch_stock_level(sku):
    # ruleid: vygl.python.insecure-transport.urllib3-http-connection-pool
    plain = HTTPConnectionPool("inventory.example.net", timeout=3.0)
    return plain.request("GET", "/stock/" + sku).data


def inventory_pool_tls():
    # ok: vygl.python.insecure-transport.urllib3-http-connection-pool
    return urllib3.HTTPSConnectionPool("inventory.example.net", port=8443, maxsize=4)


def fetch_stock_level_tls(sku):
    # ok: vygl.python.insecure-transport.urllib3-http-connection-pool
    encrypted = HTTPSConnectionPool("inventory.example.net", cert_reqs="CERT_REQUIRED")
    return encrypted.request("GET", "/stock/" + sku).data


def shared_manager():
    # ok: vygl.python.insecure-transport.urllib3-http-connection-pool
    return urllib3.PoolManager(num_pools=8, retries=urllib3.Retry(total=2))
