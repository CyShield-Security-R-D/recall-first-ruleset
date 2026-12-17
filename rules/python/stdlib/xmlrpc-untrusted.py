import xmlrpc.client
import xmlrpc.server


def make_server():
    # ruleid: vygl.python.stdlib.xmlrpc-untrusted
    server = xmlrpc.server.SimpleXMLRPCServer(("0.0.0.0", 8000))
    return server


def make_doc_server():
    # ruleid: vygl.python.stdlib.xmlrpc-untrusted
    return xmlrpc.server.DocXMLRPCServer(("localhost", 8001))


def make_client(uri):
    # ruleid: vygl.python.stdlib.xmlrpc-untrusted
    return xmlrpc.client.ServerProxy(uri)


def hardened_client(uri):
    import defusedxml.xmlrpc

    defusedxml.xmlrpc.monkey_patch()
    # ok: vygl.python.stdlib.xmlrpc-untrusted
    return xmlrpc.client.ServerProxy(uri)
