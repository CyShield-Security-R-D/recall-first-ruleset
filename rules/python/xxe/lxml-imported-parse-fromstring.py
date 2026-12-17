from lxml import etree
from lxml import objectify

import defusedxml.lxml


def parse_file(path):
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.parse(path)


def parse_string(data):
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data)


def parse_xml(data):
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.XML(data)


def parse_iter(stream):
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return list(etree.iterparse(stream))


def parse_objectify(data):
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return objectify.fromstring(data)


def parse_objectify_file(path):
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return objectify.parse(path)


def parse_safe(data):
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    return defusedxml.lxml.fromstring(data)
