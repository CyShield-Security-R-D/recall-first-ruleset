package importer

import java.io.InputStream
import javax.xml.stream.{XMLInputFactory, XMLStreamConstants}

object ManifestReader {

  def countElements(in: InputStream): Int = {
    // ruleid: vygl.scala.xxe.xmlinputfactory-external-entities
    val stax = XMLInputFactory.newInstance()
    val cursor = stax.createXMLStreamReader(in)
    var seen = 0
    while (cursor.hasNext) if (cursor.next() == XMLStreamConstants.START_ELEMENT) seen += 1
    seen
  }

  def firstTag(in: InputStream): String = {
    // ruleid: vygl.scala.xxe.xmlinputfactory-external-entities
    val cursor = XMLInputFactory.newFactory().createXMLStreamReader(in)
    cursor.nextTag()
    cursor.getLocalName
  }

  def coalescing(in: InputStream) = {
    // ruleid: vygl.scala.xxe.xmlinputfactory-external-entities
    val stax = javax.xml.stream.XMLInputFactory.newInstance()
    stax.setProperty(XMLInputFactory.IS_COALESCING, true)
    stax.createXMLEventReader(in)
  }

  def countElementsHardened(in: InputStream): Int = {
    // ok: vygl.scala.xxe.xmlinputfactory-external-entities
    val stax = XMLInputFactory.newInstance()
    stax.setProperty(XMLInputFactory.IS_SUPPORTING_EXTERNAL_ENTITIES, false)
    stax.setProperty(XMLInputFactory.SUPPORT_DTD, false)
    val cursor = stax.createXMLStreamReader(in)
    var seen = 0
    while (cursor.hasNext) if (cursor.next() == XMLStreamConstants.START_ELEMENT) seen += 1
    seen
  }

  def firstTagHardened(in: InputStream): String = {
    // ok: vygl.scala.xxe.xmlinputfactory-external-entities
    val stax = XMLInputFactory.newFactory()
    stax.setProperty("javax.xml.stream.supportDTD", false)
    val cursor = stax.createXMLStreamReader(in)
    cursor.nextTag()
    cursor.getLocalName
  }
}
