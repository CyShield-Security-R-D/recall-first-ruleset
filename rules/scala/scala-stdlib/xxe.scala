package com.example.xml

import javax.xml.parsers.DocumentBuilderFactory
import javax.servlet.http.HttpServletRequest

object XmlParsing {

  def parseDom(xml: String) = {
    val dbf = DocumentBuilderFactory.newInstance()
    // ruleid: vygl.scala.scala-stdlib.xxe
    val builder = dbf.newDocumentBuilder()
    builder.parse(new java.io.ByteArrayInputStream(xml.getBytes))
  }

  def parseScalaXml(req: HttpServletRequest) = {
    val body = req.getReader.readLine()
    // ruleid: vygl.scala.scala-stdlib.xxe
    scala.xml.XML.loadString(body)
  }

  def parseSax() = {
    val spf = javax.xml.parsers.SAXParserFactory.newInstance()
    // ruleid: vygl.scala.scala-stdlib.xxe
    val parser = spf.newSAXParser()
    parser
  }

  def parseDomSafe(xml: String) = {
    val dbf = DocumentBuilderFactory.newInstance()
    dbf.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
    // ok: vygl.scala.scala-stdlib.xxe
    val builder = dbf.newDocumentBuilder()
    builder.parse(new java.io.ByteArrayInputStream(xml.getBytes))
  }
}
