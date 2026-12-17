package jacksonxml;

import java.io.InputStream;
import javax.xml.stream.XMLInputFactory;
import javax.xml.stream.XMLStreamReader;

public class XmlinputfactoryXxe {

    public XMLStreamReader createUnsafe(InputStream in) throws Exception {
        XMLInputFactory factory = XMLInputFactory.newInstance();
        // ruleid: vygl.java.jackson-xml.xmlinputfactory-xxe
        return factory.createXMLStreamReader(in);
    }

    public XMLStreamReader createSafe(InputStream in) throws Exception {
        XMLInputFactory factory = XMLInputFactory.newInstance();
        factory.setProperty(XMLInputFactory.IS_SUPPORTING_EXTERNAL_ENTITIES, false);
        factory.setProperty(XMLInputFactory.SUPPORT_DTD, false);
        // ok: vygl.java.jackson-xml.xmlinputfactory-xxe
        return factory.createXMLStreamReader(in);
    }
}
