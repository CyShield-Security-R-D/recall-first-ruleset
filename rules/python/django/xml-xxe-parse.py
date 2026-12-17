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
