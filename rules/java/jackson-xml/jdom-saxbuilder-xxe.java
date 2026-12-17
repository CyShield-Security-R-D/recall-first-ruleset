package jacksonxml;

import java.io.InputStream;
import org.jdom2.Document;
import org.jdom2.input.SAXBuilder;

public class JdomSaxbuilderXxe {

    public Document buildUnsafe(InputStream in) throws Exception {
        SAXBuilder builder = new SAXBuilder();
        // ruleid: vygl.java.jackson-xml.jdom-saxbuilder-xxe
        return builder.build(in);
    }

    public Document buildSafe(InputStream in) throws Exception {
        SAXBuilder builder = new SAXBuilder();
        builder.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        // ok: vygl.java.jackson-xml.jdom-saxbuilder-xxe
        return builder.build(in);
    }
}
