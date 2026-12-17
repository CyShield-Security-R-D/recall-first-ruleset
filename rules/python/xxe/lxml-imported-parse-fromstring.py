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


def parse_hardened_inline(data):
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data, parser=etree.XMLParser(resolve_entities=False, no_network=True))


def parse_hardened_variable(path):
    parser = etree.XMLParser(resolve_entities=False)
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    tree = etree.parse(path, parser)
    return tree


def parse_hardened_iter(stream):
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    return list(etree.iterparse(stream, resolve_entities=False))


def parse_with_default_parser_object(data):
    parser = etree.XMLParser(remove_blank_text=True)
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data, parser=parser)


def parse_literal():
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring("<a/>")


def parse_mixed_hardened_and_default(trusted, untrusted):
    parser = etree.XMLParser(resolve_entities=False)
    # Only the call that is given the hardened parser is exempt.
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    first = etree.fromstring(untrusted)
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    second = etree.fromstring(trusted, parser=parser)
    return first, second


def parse_with_network_dtd_parser(data):
    # resolve_entities=False does not stop the parser fetching an external DTD when
    # DTD loading and network access are switched on.
    parser = etree.XMLParser(resolve_entities=False, load_dtd=True, no_network=False)
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data, parser)


def parse_with_rebuilt_parser(data):
    parser = etree.XMLParser(resolve_entities=False)
    parser = etree.XMLParser(resolve_entities=True)
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data, parser)


def parse_with_another_etree(data):
    # `etree` here is the standard library module, which this rule does not cover.
    from xml.etree import ElementTree as etree
    # ok: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data)


def parse_with_optional_lxml(data):
    # The usual optional-dependency idiom: lxml when it is installed, the standard
    # library otherwise. The name is lxml in every deployment that has lxml.
    try:
        from lxml import etree as xml_backend
    except ImportError:
        import xml.etree.ElementTree as xml_backend
    try:
        from lxml import etree
    except ImportError:
        import xml.etree.ElementTree as etree
    # ruleid: vygl.python.xxe.lxml-imported-parse-fromstring
    return etree.fromstring(data)
