import ssl

import aiohttp


async def get_ssl_false(session, url):
    # ruleid: vygl.python.aiohttp.client-tls-verification-disabled
    return await session.get(url, ssl=False)


async def post_verify_ssl_false(session, url):
    # ruleid: vygl.python.aiohttp.client-tls-verification-disabled
    return await session.post(url, verify_ssl=False)


def connector_ssl_false():
    # ruleid: vygl.python.aiohttp.client-tls-verification-disabled
    return aiohttp.TCPConnector(ssl=False)


def connector_unverified():
    # ruleid: vygl.python.aiohttp.client-tls-verification-disabled
    return aiohttp.TCPConnector(ssl=ssl._create_unverified_context())


async def get_unverified(session, url):
    # ruleid: vygl.python.aiohttp.client-tls-verification-disabled
    return await session.get(url, ssl=ssl._create_unverified_context())


def connector_safe():
    ctx = ssl.create_default_context(cafile="/etc/ssl/certs/ca-bundle.crt")
    # ok: vygl.python.aiohttp.client-tls-verification-disabled
    return aiohttp.TCPConnector(ssl=ctx)
