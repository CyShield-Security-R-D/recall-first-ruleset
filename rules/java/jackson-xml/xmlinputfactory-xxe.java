import java.io.InputStream;
import java.io.Reader;
import javax.xml.stream.XMLEventReader;
import javax.xml.stream.XMLInputFactory;
import javax.xml.stream.XMLOutputFactory;
import javax.xml.stream.XMLStreamException;
import javax.xml.stream.XMLStreamReader;
import com.ctc.wstx.stax.WstxInputFactory;
import com.fasterxml.jackson.dataformat.xml.XmlFactory;
import com.fasterxml.jackson.dataformat.xml.XmlMapper;

// Warehouse stock-feed importer: suppliers push XML delivery manifests which are streamed
// with StAX or mapped onto objects with Jackson.
public class SupplierManifestImporter {

    public int countPallets(InputStream manifest) throws XMLStreamException {
        XMLInputFactory stax = XMLInputFactory.newInstance();
        // ruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        XMLStreamReader cursor = stax.createXMLStreamReader(manifest);
        int pallets = 0;
        while (cursor.hasNext()) {
            if (cursor.next() == XMLStreamReader.START_ELEMENT && "pallet".equals(cursor.getLocalName())) {
                pallets++;
            }
        }
        return pallets;
    }

    public XMLEventReader deliveryEvents(Reader manifest) throws XMLStreamException {
        XMLInputFactory events = XMLInputFactory.newFactory();
        events.setProperty(XMLInputFactory.IS_COALESCING, true);
        // ruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        return events.createXMLEventReader(manifest);
    }

    public XmlMapper legacyFeedMapper() {
        XMLInputFactory woodstox = new WstxInputFactory();
        // ruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        return new XmlMapper(woodstox, XMLOutputFactory.newFactory());
    }

    public XmlFactory partnerFeedFactory() {
        XMLInputFactory partnerInput = XMLInputFactory.newInstance();
        // ruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        return new XmlFactory(partnerInput, XMLOutputFactory.newInstance());
    }

    public String firstSku(InputStream manifest) throws XMLStreamException {
        // ruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        XMLStreamReader quick = XMLInputFactory.newFactory().createXMLStreamReader(manifest, "UTF-8");
        quick.nextTag();
        return quick.getAttributeValue(null, "sku");
    }

    public XMLStreamReader hardenedReader(InputStream manifest) throws XMLStreamException {
        XMLInputFactory locked = XMLInputFactory.newInstance();
        locked.setProperty(XMLInputFactory.IS_SUPPORTING_EXTERNAL_ENTITIES, false);
        locked.setProperty(XMLInputFactory.SUPPORT_DTD, false);
        // ok: vygl.java.jackson-xml.xmlinputfactory-xxe
        return locked.createXMLStreamReader(manifest);
    }

    public XMLEventReader noDtdEvents(Reader manifest) throws XMLStreamException {
        XMLInputFactory noDtd = XMLInputFactory.newFactory();
        noDtd.setProperty(XMLInputFactory.SUPPORT_DTD, Boolean.FALSE);
        // ok: vygl.java.jackson-xml.xmlinputfactory-xxe
        return noDtd.createXMLEventReader(manifest);
    }

    public XmlMapper hardenedWoodstoxMapper() {
        XMLInputFactory woodstox = new WstxInputFactory();
        woodstox.setProperty("javax.xml.stream.isSupportingExternalEntities", false);
        // ok: vygl.java.jackson-xml.xmlinputfactory-xxe
        return new XmlMapper(woodstox, XMLOutputFactory.newFactory());
    }

    public XmlMapper defaultMapper() {
        // ok: vygl.java.jackson-xml.xmlinputfactory-xxe
        return new XmlMapper();
    }

    // newDefaultFactory() (Java 9+) returns the same unhardened JDK factory but is not a
    // recognised constructor.
    public XMLStreamReader builtInReader(InputStream manifest) throws XMLStreamException {
        XMLInputFactory jdkDefault = XMLInputFactory.newDefaultFactory();
        // todoruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        return jdkDefault.createXMLStreamReader(manifest);
    }
}
