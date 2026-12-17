package jacksonxml;

import java.io.InputStream;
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
}
