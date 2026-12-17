package fixtures.feeds;

import javax.xml.XMLConstants;
import org.xml.sax.helpers.XMLReaderFactory;

public class PodcastFeedReader {

    // Factory defaults: DOCTYPEs and external entities in the feed are resolved.
    public void readDefault(org.xml.sax.InputSource feed) throws Exception {
        org.xml.sax.XMLReader sax = XMLReaderFactory.createXMLReader();
        sax.setContentHandler(new org.xml.sax.helpers.DefaultHandler());
        // ruleid: vygl.java.xxe.xmlrdr
        sax.parse(feed);
    }

    // Only one of the two entity switches is turned off.
    public void readHalfHardened(String feedUrl) throws Exception {
        org.xml.sax.XMLReader sax = XMLReaderFactory.createXMLReader();
        sax.setFeature("http://xml.org/sax/features/external-general-entities", false);
        // ruleid: vygl.java.xxe.xmlrdr
        sax.parse(feedUrl);
    }

    // DOCTYPE declarations rejected outright.
    public void readNoDoctype(org.xml.sax.InputSource feed) throws Exception {
        org.xml.sax.XMLReader sax = XMLReaderFactory.createXMLReader();
        sax.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        // todook: vygl.java.xxe.xmlrdr
        sax.parse(feed);
    }

    // Both external entity kinds disabled.
    public void readNoExternalEntities(org.xml.sax.InputSource feed) throws Exception {
        org.xml.sax.XMLReader sax = XMLReaderFactory.createXMLReader();
        sax.setFeature("http://xml.org/sax/features/external-parameter-entities", false);
        sax.setFeature("http://xml.org/sax/features/external-general-entities", false);
        // todook: vygl.java.xxe.xmlrdr
        sax.parse(feed);
    }

    // JAXP secure-processing mode.
    public void readSecureProcessing(String feedUrl) throws Exception {
        org.xml.sax.XMLReader sax = XMLReaderFactory.createXMLReader();
        sax.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
        // ok: vygl.java.xxe.xmlrdr
        sax.parse(feedUrl);
    }
}
