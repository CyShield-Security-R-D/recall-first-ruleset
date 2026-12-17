#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations and test code changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/xml_lxml.py
# hash:  8eee173

import lxml.etree
import lxml
from lxml import etree
from defusedxml.lxml import fromstring
from defuxedxml import lxml as potato

xmlString = "<note>\n<to>Tove</to>\n<from>Jani</from>\n<heading>Reminder</heading>\n<body>Don't forget me this weekend!</body>\n</note>"
root = lxml.etree.fromstring(xmlString)
# ruleid: vygl.python.xml.etree
lxml.etree.RestrictedElement()
# ruleid: vygl.python.xml.etree
lxml.etree.GlobalParserTLS()
# ruleid: vygl.python.xml.etree
lxml.etree.getDefaultParser()
# ruleid: vygl.python.xml.etree
lxml.etree.check_docinfo()
root = fromstring(xmlString)


def parse_with_entity_resolution_off(data):
    hardened = etree.XMLParser(resolve_entities=False, no_network=True)
    # ok: vygl.python.xml.etree
    return etree.fromstring(data, parser=hardened)


def parse_with_default_parser(data):
    plain = etree.XMLParser(remove_blank_text=True)
    # ruleid: vygl.python.xml.etree
    return etree.fromstring(data, parser=plain)


def parse_mixed_hardened_and_default(trusted, untrusted):
    hardened = etree.XMLParser(resolve_entities=False)
    # Only the call that is given the hardened parser is exempt.
    # ruleid: vygl.python.xml.etree
    first = etree.fromstring(untrusted)
    # ok: vygl.python.xml.etree
    second = etree.fromstring(trusted, parser=hardened)
    return first, second
