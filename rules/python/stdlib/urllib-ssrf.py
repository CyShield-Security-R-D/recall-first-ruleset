import ftplib
import http.client
import imaplib
import pycurl
import smtplib
import socket
import telnetlib
import urllib.request
import urllib3
import xmlrpc.client
from urllib.parse import urlparse

import flask
from flask import request

app = flask.Flask(__name__)

ALLOWED_HOSTS = {"api.example.com", "cdn.example.com"}


@app.route("/fetch")
def fetch():
    url = request.args.get("url")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    return urllib.request.urlopen(url).read()


@app.route("/proxy")
def proxy():
    target = request.args.get("target")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    return urllib.request.Request(target)


@app.route("/download")
def download():
    src = request.args.get("src")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    urllib.request.urlretrieve(src, "/tmp/out")


def django_httpclient(request):
    host = request.GET.get("host")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    conn = http.client.HTTPSConnection(host)
    return conn


def fastapi_socket(request):
    host = request.query_params["host"]
    # ruleid: vygl.python.stdlib.urllib-ssrf
    socket.create_connection((host, 80))


def ftp_fetch(request):
    host = request.POST.get("host")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    ftplib.FTP(host)


def smtp_connect(request):
    host = request.GET.get("host")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    smtplib.SMTP(host)


def imap_connect(request):
    host = request.GET.get("host")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    imaplib.IMAP4_SSL(host)


def telnet_connect(request):
    host = request.GET.get("host")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    telnetlib.Telnet(host)


def urllib3_module_fetch(request):
    url = request.GET.get("url")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    urllib3.request("GET", url)


def socket_connect(request):
    host = request.GET.get("host")
    s = socket.socket()
    # ruleid: vygl.python.stdlib.urllib-ssrf
    s.connect((host, 80))


def xmlrpc_proxy(request):
    uri = request.query_params.get("uri")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    xmlrpc.client.ServerProxy(uri)


def httpclient_request(request):
    host = request.GET.get("host")
    # ruleid: vygl.python.stdlib.urllib-ssrf
    http.client.HTTPSConnection(host).request("GET", "/")


def pycurl_fetch(request):
    url = request.GET.get("url")
    c = pycurl.Curl()
    # ruleid: vygl.python.stdlib.urllib-ssrf
    c.setopt(pycurl.URL, url)


@app.route("/safe")
def safe_fetch():
    url = request.args.get("url")
    parsed = urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        flask.abort(400)
    # ok: vygl.python.stdlib.urllib-ssrf
    return urllib.request.urlopen("https://api.example.com/status").read()
