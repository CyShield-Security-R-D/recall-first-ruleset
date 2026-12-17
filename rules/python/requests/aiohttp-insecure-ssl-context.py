import ssl

import aiohttp


async def fetch_insecure():
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
        async with session.get("https://api.example.com", ssl=False) as resp:
            return await resp.text()


async def fetch_legacy_insecure():
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
        async with session.post("https://api.example.com", verify_ssl=False) as resp:
            return await resp.text()


async def fetch_patch_insecure():
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
        async with session.patch("https://api.example.com", ssl=False) as resp:
            return await resp.text()


def insecure_connector():
    # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
    return aiohttp.TCPConnector(ssl=False)


def session_with_insecure_connector():
    # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
    return aiohttp.ClientSession(connector=aiohttp.TCPConnector(ssl=False))


def insecure_context_connector():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
    return aiohttp.TCPConnector(ssl=ctx)


async def fetch_insecure_context():
    ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    ctx.verify_mode = ssl.CERT_NONE
    async with aiohttp.ClientSession() as session:
        # ruleid: vygl.python.requests.aiohttp-insecure-ssl-context
        async with session.get("https://api.example.com", ssl=ctx) as resp:
            return await resp.text()


async def fetch_secure():
    ctx = ssl.create_default_context(cafile="/etc/ssl/certs/internal-ca.pem")
    async with aiohttp.ClientSession() as session:
        # ok: vygl.python.requests.aiohttp-insecure-ssl-context
        async with session.get("https://api.example.com", ssl=ctx) as resp:
            return await resp.text()
