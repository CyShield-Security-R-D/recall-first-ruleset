import xml.sax
from xml import sax
from xml.sax import make_parser, parseString

import defusedxml.sax


def parse_dotted(source, handler):
    # ruleid: vygl.python.xxe.sax-parse
    xml.sax.parse(source, handler)


def parse_string_dotted(data, handler):
    # ruleid: vygl.python.xxe.sax-parse
    xml.sax.parseString(data, handler)


def make_parser_dotted():
    # ruleid: vygl.python.xxe.sax-parse
    return xml.sax.make_parser()


def expat_factory():
    # ruleid: vygl.python.xxe.sax-parse
    return xml.sax.expatreader.create_parser()


def parse_aliased(source, handler):
    # ruleid: vygl.python.xxe.sax-parse
    sax.parse(source, handler)


def make_parser_bare():
    # ruleid: vygl.python.xxe.sax-parse
    return make_parser()


def parse_string_bare(data, handler):
    # ruleid: vygl.python.xxe.sax-parse
    parseString(data, handler)


def parse_safe(data, handler):
    # ok: vygl.python.xxe.sax-parse
    defusedxml.sax.parseString(data, handler)
