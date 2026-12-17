import xml.sax
from xml.sax import handler
from xml.sax.handler import feature_external_ges, feature_external_pes


def enable_ges_dotted():
    parser = xml.sax.make_parser()
    # ruleid: vygl.python.xxe.sax-enable-external-entities
    parser.setFeature(xml.sax.handler.feature_external_ges, True)
    return parser


def enable_ges_handler():
    parser = xml.sax.make_parser()
    # ruleid: vygl.python.xxe.sax-enable-external-entities
    parser.setFeature(handler.feature_external_ges, True)
    return parser


def enable_ges_bare():
    parser = xml.sax.make_parser()
    # ruleid: vygl.python.xxe.sax-enable-external-entities
    parser.setFeature(feature_external_ges, True)
    return parser


def enable_pes_dotted():
    parser = xml.sax.make_parser()
    # ruleid: vygl.python.xxe.sax-enable-external-entities
    parser.setFeature(xml.sax.handler.feature_external_pes, True)
    return parser


def disable_ges():
    parser = xml.sax.make_parser()
    # ok: vygl.python.xxe.sax-enable-external-entities
    parser.setFeature(xml.sax.handler.feature_external_ges, False)
    return parser
