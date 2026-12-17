package jacksonxml;

import java.io.InputStream;
import javax.xml.XMLConstants;
import javax.xml.parsers.DocumentBuilder;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;

public class DocumentbuilderfactoryXxe {

    public Document parseUnsafe(InputStream in) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        // ruleid: vygl.java.jackson-xml.documentbuilderfactory-xxe
        DocumentBuilder builder = factory.newDocumentBuilder();
        return builder.parse(in);
    }

    public Document parseSafe(InputStream in) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        // ok: vygl.java.jackson-xml.documentbuilderfactory-xxe
        DocumentBuilder builder = factory.newDocumentBuilder();
        return builder.parse(in);
    }

    public Document parseChained(InputStream in) throws Exception {
        // ruleid: vygl.java.jackson-xml.documentbuilderfactory-xxe
        DocumentBuilder builder = DocumentBuilderFactory.newInstance().newDocumentBuilder();
        return builder.parse(in);
    }

    public Document parseChainedDefault(InputStream in) throws Exception {
        // ruleid: vygl.java.jackson-xml.documentbuilderfactory-xxe
        return DocumentBuilderFactory.newDefaultInstance().newDocumentBuilder().parse(in);
    }

    public Document parseSafeExternalDtd(InputStream in) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
        // ok: vygl.java.jackson-xml.documentbuilderfactory-xxe
        DocumentBuilder builder = factory.newDocumentBuilder();
        return builder.parse(in);
    }

    public Document parseSafeStoredThenChained(InputStream in) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        // ok: vygl.java.jackson-xml.documentbuilderfactory-xxe
        return factory.newDocumentBuilder().parse(in);
    }
}
