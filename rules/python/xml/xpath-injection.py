import lxml.etree
from lxml import etree


def search_percent(tree, name):
    # ruleid: vygl.python.xml.xpath-injection
    return tree.xpath(".//user[name/text()='%s']" % name)


def search_format(tree, name):
    # ruleid: vygl.python.xml.xpath-injection
    return tree.xpath(".//user[@id='{}']".format(name))


def search_fstring(tree, name):
    # ruleid: vygl.python.xml.xpath-injection
    return tree.xpath(f".//user[@id='{name}']")


def search_concat(tree, name):
    # ruleid: vygl.python.xml.xpath-injection
    return tree.xpath(".//user[@id='" + name + "']")


def compiled(name):
    # ruleid: vygl.python.xml.xpath-injection
    return lxml.etree.XPath(".//user[@id='%s']" % name)


def elementtree_find(root, tag):
    # ruleid: vygl.python.xml.xpath-injection
    return root.find(f".//{tag}")


# safe — constant XPath, no interpolation
def safe_constant(tree):
    # ok: vygl.python.xml.xpath-injection
    return tree.xpath(".//user[name/text()='admin']")


# safe — parameterized via lxml variable binding
def safe_parameterized(tree, name):
    # ok: vygl.python.xml.xpath-injection
    return tree.xpath(".//user[name/text()=$n]", n=name)
