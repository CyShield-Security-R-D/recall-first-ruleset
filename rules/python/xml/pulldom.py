#!/usr/bin/env python
# License: Apache 2.0 (c) PyCQA
# Modified for vygl-rules: test annotations changed.
# source: https://github.com/PyCQA/bandit/blob/master/examples/xml_minidom.py
# hash:  8eee173

from xml.dom.pulldom import parseString as badParseString
from defusedxml.pulldom import parseString as goodParseString

from xml.dom.pulldom import parse as badParse
from defusedxml.pulldom import parse as goodParse

def foo(str):
  # ruleid: vygl.python.xml.pulldom
  a = badParseString(str)
  print(a)
  b = goodParseString(str)
  print(b)

  # ruleid: vygl.python.xml.pulldom
  a = badParse(str)
  print(a)
  # ok: vygl.python.xml.pulldom
  b = goodParse(str)
  print(b)
