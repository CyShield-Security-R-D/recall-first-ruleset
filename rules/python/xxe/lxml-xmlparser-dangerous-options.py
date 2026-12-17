from lxml import etree
from lxml.etree import XMLParser


def parser_resolve_entities():
    # ruleid: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return etree.XMLParser(resolve_entities=True)


def parser_no_network():
    # ruleid: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return etree.XMLParser(no_network=False)


def parser_load_dtd():
    # ruleid: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return etree.XMLParser(load_dtd=True, resolve_entities=False)


def parser_dtd_validation():
    # ruleid: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return etree.XMLParser(dtd_validation=True)


def parser_compat():
    # ruleid: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return etree.ETCompatXMLParser(resolve_entities=True)


def parser_bare():
    # ruleid: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return XMLParser(no_network=False, load_dtd=True)


def parser_safe():
    # ok: vygl.python.xxe.lxml-xmlparser-dangerous-options
    return etree.XMLParser(resolve_entities=False, no_network=True, load_dtd=False)
