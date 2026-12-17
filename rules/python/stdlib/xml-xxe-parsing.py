import xml.dom.minidom
import xml.etree.ElementTree as ET
import xml.sax

import defusedxml.ElementTree as DefusedET


def parse_upload(xml_bytes):
    # ruleid: vygl.python.stdlib.xml-xxe-parsing
    return ET.fromstring(xml_bytes)


def parse_file(path):
    # ruleid: vygl.python.stdlib.xml-xxe-parsing
    return ET.parse(path)


def parse_dom(xml_text):
    # ruleid: vygl.python.stdlib.xml-xxe-parsing
    return xml.dom.minidom.parseString(xml_text)


def parse_sax(path, handler):
    parser = xml.sax.make_parser()
    parser.setContentHandler(handler)
    # ruleid: vygl.python.stdlib.xml-xxe-parsing
    xml.sax.make_parser().parse(path)


def safe_defused(xml_bytes):
    # ok: vygl.python.stdlib.xml-xxe-parsing
    return DefusedET.fromstring(xml_bytes)
