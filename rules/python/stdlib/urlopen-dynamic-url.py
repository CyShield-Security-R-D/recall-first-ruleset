import urllib.request


def fetch(url):
    # ruleid: vygl.python.stdlib.urlopen-dynamic-url
    return urllib.request.urlopen(url).read()


def make_req(url):
    # ruleid: vygl.python.stdlib.urlopen-dynamic-url
    return urllib.request.Request(url)


def retrieve(url, dest):
    # ruleid: vygl.python.stdlib.urlopen-dynamic-url
    urllib.request.urlretrieve(url, dest)


def fetch_built(base, path):
    target = base + path
    # ruleid: vygl.python.stdlib.urlopen-dynamic-url
    return urllib.request.urlopen(target).read()


# safe — fixed, allow-listed literal URL
def fetch_const():
    # ok: vygl.python.stdlib.urlopen-dynamic-url
    return urllib.request.urlopen("https://api.example.com/status").read()
