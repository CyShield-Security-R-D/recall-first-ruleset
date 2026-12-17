import xml.dom.minidom
import xml.etree.ElementTree as ET

import defusedxml.ElementTree
import flask
from flask import request
from lxml import etree

app = flask.Flask(__name__)


@app.route("/flask-etree", methods=["POST"])
def flask_etree():
    data = request.data
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return str(ET.fromstring(data))


@app.route("/flask-lxml", methods=["POST"])
def flask_lxml():
    body = request.get_data()
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return str(etree.fromstring(body))


@app.route("/flask-minidom", methods=["POST"])
def flask_minidom():
    payload = request.stream.read()
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return xml.dom.minidom.parseString(payload).toxml()


def django_etree(request):
    body = request.body
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return ET.fromstring(body)


def django_lxml_parse(request):
    raw = request.POST.get("xml")
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return etree.fromstring(raw)


async def fastapi_etree(request):
    body = await request.body()
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return ET.fromstring(body)


@app.route("/safe", methods=["POST"])
def safe_defused():
    data = request.data
    # ok: vygl.python.xxe.taint-request-to-xml-parse
    return str(defusedxml.ElementTree.fromstring(data))


@app.route("/hardened", methods=["POST"])
def lxml_hardened_parser():
    data = request.data
    # A parser that does not resolve entities is the documented lxml hardening.
    # ok: vygl.python.xxe.taint-request-to-xml-parse
    doc = etree.XML(data, parser=etree.XMLParser(resolve_entities=False))
    hardened = etree.XMLParser(resolve_entities=False, no_network=True)
    # ok: vygl.python.xxe.taint-request-to-xml-parse
    other = etree.fromstring(data, hardened)
    return str(doc) + str(other)


@app.route("/plain-parser", methods=["POST"])
def lxml_plain_parser():
    data = request.data
    plain = etree.XMLParser(remove_blank_text=True)
    # A parser object that keeps the default entity handling is not a fix.
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    doc = etree.fromstring(data, parser=plain)
    hardened = etree.XMLParser(resolve_entities=False)
    # Only the call that receives the hardened parser is exempt.
    # ruleid: vygl.python.xxe.taint-request-to-xml-parse
    return str(doc) + str(etree.fromstring(data))
