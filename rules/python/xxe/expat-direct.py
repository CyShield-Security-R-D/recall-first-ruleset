import xml.parsers.expat
from xml.parsers import expat
from xml.parsers.expat import ParserCreate

import defusedxml.ElementTree


def parse_dotted(data):
    # ruleid: vygl.python.xxe.expat-direct
    p = xml.parsers.expat.ParserCreate()
    p.Parse(data, True)
    return p


def parse_aliased(data):
    # ruleid: vygl.python.xxe.expat-direct
    p = expat.ParserCreate()
    p.Parse(data, True)
    return p


def parse_bare(stream):
    # ruleid: vygl.python.xxe.expat-direct
    p = ParserCreate()
    p.ParseFile(stream)
    return p


def parse_safe(data):
    # ok: vygl.python.xxe.expat-direct
    return defusedxml.ElementTree.fromstring(data)
