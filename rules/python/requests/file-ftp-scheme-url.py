import urllib.parse
import urllib.request


def read_local_file():
    # ruleid: vygl.python.requests.file-ftp-scheme-url
    return urllib.request.urlopen("file:///etc/passwd").read()


def fetch_ftp():
    # ruleid: vygl.python.requests.file-ftp-scheme-url
    return urllib.request.urlretrieve("ftp://files.example.com/dump.tar", "/tmp/dump.tar")


def fetch_gopher():
    # ruleid: vygl.python.requests.file-ftp-scheme-url
    return urllib.request.urlopen("gopher://127.0.0.1:6379/_INFO").read()


def build_file_request():
    # ruleid: vygl.python.requests.file-ftp-scheme-url
    req = urllib.request.Request("file:///var/log/app.log")
    return urllib.request.urlopen(req).read()


def fetch_https():
    # ok: vygl.python.requests.file-ftp-scheme-url
    return urllib.request.urlopen("https://api.example.com/data").read()


def fetch_scheme_allowlisted(url):
    # Mitigation named by the rule message: explicit scheme allowlist before
    # the URL is opened.
    if urllib.parse.urlparse(url).scheme not in {"http", "https"}:
        raise ValueError("scheme not allowed")
    # ok: vygl.python.requests.file-ftp-scheme-url
    return urllib.request.urlopen(url).read()
