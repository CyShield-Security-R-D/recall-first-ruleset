import lxml.etree
import xml.etree.ElementTree as ET
from xml.dom import minidom
import defusedxml.ElementTree as DET


def parse_lxml(request):
    body = request.body
    # ruleid: vygl.python.django.xml-xxe-parse
    return lxml.etree.fromstring(body)


def parse_etree(request):
    doc = request.POST.get("xml")
    # ruleid: vygl.python.django.xml-xxe-parse
    return ET.fromstring(doc)


def parse_minidom(request):
    f = request.FILES["doc"]
    # ruleid: vygl.python.django.xml-xxe-parse
    return minidom.parseString(f.read())


def parse_safe(request):
    body = request.body
    # ok: vygl.python.django.xml-xxe-parse
    return DET.fromstring(body)


def parse_with_hardened_parser(request):
    body = request.body
    # A parser that does not resolve entities is the documented lxml hardening.
    # ok: vygl.python.django.xml-xxe-parse
    doc = lxml.etree.fromstring(body, parser=lxml.etree.XMLParser(resolve_entities=False))
    hardened = lxml.etree.XMLParser(resolve_entities=False, no_network=True)
    # ok: vygl.python.django.xml-xxe-parse
    other = lxml.etree.XML(body, hardened)
    return doc, other


def parse_with_plain_parser(request):
    body = request.body
    plain = lxml.etree.XMLParser(remove_blank_text=True)
    # A parser object that keeps the default entity handling is not a fix.
    # ruleid: vygl.python.django.xml-xxe-parse
    doc = lxml.etree.fromstring(body, parser=plain)
    hardened = lxml.etree.XMLParser(resolve_entities=False)
    # Only the call that receives the hardened parser is exempt.
    # ruleid: vygl.python.django.xml-xxe-parse
    return doc, lxml.etree.fromstring(body)
