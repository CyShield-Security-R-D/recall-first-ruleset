import xmlrpc.client
import xmlrpc.server
from xmlrpc import client

import defusedxml.xmlrpc


def decode_response(payload):
    # ruleid: vygl.python.xxe.xmlrpc-untrusted
    params, method = xmlrpc.client.loads(payload)
    return params, method


def make_proxy(url):
    # ruleid: vygl.python.xxe.xmlrpc-untrusted
    return xmlrpc.client.ServerProxy(url)


def make_server(addr):
    # ruleid: vygl.python.xxe.xmlrpc-untrusted
    return xmlrpc.server.SimpleXMLRPCServer(addr)


def make_doc_server(addr):
    # ruleid: vygl.python.xxe.xmlrpc-untrusted
    return xmlrpc.server.DocXMLRPCServer(addr)


def decode_aliased(payload):
    # ruleid: vygl.python.xxe.xmlrpc-untrusted
    return client.loads(payload)


def hardened_proxy(url):
    defusedxml.xmlrpc.monkey_patch()
    # ok: vygl.python.xxe.xmlrpc-untrusted
    return xmlrpc.client.ServerProxy(url)
