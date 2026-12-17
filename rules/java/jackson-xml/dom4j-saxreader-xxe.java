package jacksonxml;

import java.io.InputStream;
import org.dom4j.Document;
import org.dom4j.io.SAXReader;

public class Dom4jSaxreaderXxe {

    public Document readUnsafe(InputStream in) throws Exception {
        SAXReader reader = new SAXReader();
        // ruleid: vygl.java.jackson-xml.dom4j-saxreader-xxe
        return reader.read(in);
    }

    public Document readSafe(InputStream in) throws Exception {
        SAXReader reader = new SAXReader();
        reader.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
        // ok: vygl.java.jackson-xml.dom4j-saxreader-xxe
        return reader.read(in);
    }
}
