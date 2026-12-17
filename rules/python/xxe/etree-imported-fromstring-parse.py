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


def parse_with_entity_resolution_off(data):
    # ok: vygl.python.xxe.etree-imported-fromstring-parse
    parser = ET.XMLParser(encoding="utf-8", resolve_entities=False)
    # ok: vygl.python.xxe.etree-imported-fromstring-parse
    return ET.fromstring(data, parser=parser)


def parse_with_plain_parser(data):
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    parser = ET.XMLParser(encoding="utf-8")
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    return ET.fromstring(data, parser=parser)


def parse_mixed_hardened_and_default(trusted, untrusted):
    # ok: vygl.python.xxe.etree-imported-fromstring-parse
    parser = ET.XMLParser(resolve_entities=False)
    # Only the call that is given the hardened parser is exempt.
    # ruleid: vygl.python.xxe.etree-imported-fromstring-parse
    first = ET.fromstring(untrusted)
    # ok: vygl.python.xxe.etree-imported-fromstring-parse
    second = ET.fromstring(trusted, parser=parser)
    return first, second
