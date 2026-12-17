import xml.etree.ElementTree as ET
from xml.etree.ElementTree import fromstring, iterparse, parse as et_parse
from xml.etree import ElementTree

import defusedxml.ElementTree


def parse_aliased(data):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    return ET.fromstring(data)


def parse_aliased_file(path):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    return ET.parse(path)


def parse_aliased_iter(stream):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    for event, elem in ET.iterparse(stream):
        yield elem


def parse_module_attr(data):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    return ElementTree.fromstring(data)


def parse_bare_fromstring(data):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    return fromstring(data)


def parse_bare_iterparse(stream):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    return list(iterparse(stream))


def parse_safe(data):
    # ok: vygl.python.xxe.etree-imported-fromstring-parse
    return defusedxml.ElementTree.fromstring(data)
