#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/xml_minidom.py
# hash:  8eee173

from xml.dom.minidom import parseString as badParseString
from defusedxml.minidom import parseString as goodParseString

from xml.dom.minidom import parse as badParse
from defusedxml.minidom import parse as goodParse

def foo(str):
  # ruleid: vygl.python.xml.minidom
  a = badParseString(str)
  print(a)
  # ok: vygl.python.xml.minidom
  b = goodParseString(str)
  print(b)

  # ruleid: vygl.python.xml.minidom
  a = badParse(str)
  print(a)
  # ok: vygl.python.xml.minidom
  b = goodParse(str)
  print(b)
