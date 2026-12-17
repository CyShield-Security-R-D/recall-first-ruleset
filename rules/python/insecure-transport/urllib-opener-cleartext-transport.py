import urllib.request


def pull_exchange_rates():
    fetcher = urllib.request.OpenerDirector()
    fetcher.add_handler(urllib.request.HTTPHandler())
    # ruleid: vygl.python.insecure-transport.urllib-opener-cleartext-transport
    return fetcher.open("http://rates.example.org/daily.json").read()


def mirror_firmware(destination):
    legacy = urllib.request.URLopener()
    # ruleid: vygl.python.insecure-transport.urllib-opener-cleartext-transport
    legacy.retrieve("ftp://mirror.example.org/fw/latest.bin", destination)


def probe_console():
    # ruleid: vygl.python.insecure-transport.urllib-opener-cleartext-transport
    return urllib.request.FancyURLopener().open("HTTP://console.example.org/ping", None)


def pull_exchange_rates_tls():
    fetcher = urllib.request.OpenerDirector()
    fetcher.add_handler(urllib.request.HTTPSHandler())
    # ok: vygl.python.insecure-transport.urllib-opener-cleartext-transport
    return fetcher.open("https://rates.example.org/daily.json").read()


def mirror_from_config(endpoint, destination):
    legacy = urllib.request.URLopener()
    # ok: vygl.python.insecure-transport.urllib-opener-cleartext-transport
    legacy.retrieve(endpoint, destination)


def read_local_cache():
    # ok: vygl.python.insecure-transport.urllib-opener-cleartext-transport
    return urllib.request.FancyURLopener().open("file:///var/cache/rates/daily.json")
