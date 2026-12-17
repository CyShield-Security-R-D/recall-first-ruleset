package jacksonxml;

import java.io.InputStream;
import javax.xml.XMLConstants;
import javax.xml.parsers.SAXParser;
import javax.xml.parsers.SAXParserFactory;
import org.xml.sax.helpers.DefaultHandler;

public class SaxparserfactoryXxe {

    public void parseUnsafe(InputStream in) throws Exception {
        SAXParserFactory factory = SAXParserFactory.newInstance();
        // ruleid: vygl.java.jackson-xml.saxparserfactory-xxe
        SAXParser parser = factory.newSAXParser();
        parser.parse(in, new DefaultHandler());
    }

    public void parseSafe(InputStream in) throws Exception {
        SAXParserFactory factory = SAXParserFactory.newInstance();
        factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
        // ok: vygl.java.jackson-xml.saxparserfactory-xxe
        SAXParser parser = factory.newSAXParser();
        parser.parse(in, new DefaultHandler());
    }

    public void parseChained(InputStream in) throws Exception {
        // ruleid: vygl.java.jackson-xml.saxparserfactory-xxe
        SAXParser parser = SAXParserFactory.newInstance().newSAXParser();
        parser.parse(in, new DefaultHandler());
    }

    public void parseSafeStoredThenChained(InputStream in) throws Exception {
        SAXParserFactory factory = SAXParserFactory.newInstance();
        factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        // ok: vygl.java.jackson-xml.saxparserfactory-xxe
        factory.newSAXParser().parse(in, new DefaultHandler());
    }
}
