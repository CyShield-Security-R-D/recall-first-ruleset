package fixtures.statements;

import javax.xml.transform.Transformer;
import javax.xml.transform.TransformerFactory;

public class StatementStyler {

    String sheetFolder = "/opt/statements/xsl/";

    private final TransformerFactory xsltFactory = TransformerFactory.newInstance();

    // The caller picks which stylesheet from the classpath gets compiled and executed.
    public Transformer byThemeName(String theme) throws Exception {
        java.io.InputStream sheet = getClass().getResourceAsStream("/themes/" + theme + ".xsl");
        javax.xml.transform.Source compiled = new javax.xml.transform.stream.StreamSource(sheet);
        // ruleid: vygl.java.xml.xslttransform
        return xsltFactory.newTransformer(compiled);
    }

    // Stylesheet file located under a fixed folder but named by the caller.
    public Transformer byFileName(String fileName) throws Exception {
        java.io.InputStream sheet = getClass().getResourceAsStream(sheetFolder + fileName);
        // ruleid: vygl.java.xml.xslttransform
        return xsltFactory.newTransformer(new javax.xml.transform.stream.StreamSource(sheet));
    }

    // Bundled stylesheet, the name is not influenced by anyone.
    public Transformer defaultStyle() throws Exception {
        java.io.InputStream sheet = getClass().getResourceAsStream("/themes/classic.xsl");
        // ok: vygl.java.xml.xslttransform
        return xsltFactory.newTransformer(new javax.xml.transform.stream.StreamSource(sheet));
    }

    // The parameter only selects between two fixed stylesheets.
    public Transformer compactOrFull(boolean compact) throws Exception {
        java.io.InputStream sheet = new java.io.FileInputStream(compact ? "/opt/statements/xsl/compact.xsl" : "/opt/statements/xsl/full.xsl");
        // ok: vygl.java.xml.xslttransform
        return xsltFactory.newTransformer(new javax.xml.transform.stream.StreamSource(sheet));
    }
}
