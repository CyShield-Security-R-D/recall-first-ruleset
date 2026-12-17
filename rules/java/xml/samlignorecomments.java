package fixtures.sso;

import org.opensaml.xml.parse.BasicParserPool;

public class AssertionParserSetup {

    // Comments stay in the DOM, so "admin<!-- -->@evil.test" style NameIDs get truncated later.
    public BasicParserPool lenientPool() {
        BasicParserPool keepsComments = new BasicParserPool();
        keepsComments.setNamespaceAware(true);
        // ruleid: vygl.java.xml.samlignorecomments
        keepsComments.setIgnoreComments(false);
        return keepsComments;
    }

    public void reconfigure(BasicParserPool sharedPool, boolean pretty) {
        sharedPool.setMaxPoolSize(pretty ? 4 : 16);
        // ruleid: vygl.java.xml.samlignorecomments
        sharedPool.setIgnoreComments(false);
    }

    // Comments are discarded while parsing (also the library default).
    public BasicParserPool strictPool() {
        BasicParserPool dropsComments = new BasicParserPool();
        dropsComments.setNamespaceAware(true);
        dropsComments.setExpandEntityReferences(false);
        // ok: vygl.java.xml.samlignorecomments
        dropsComments.setIgnoreComments(true);
        return dropsComments;
    }

    // An unrelated formatter option with the same setter name.
    public void tuneReportWriter(MetadataPrettyPrinter printer) {
        // ok: vygl.java.xml.samlignorecomments
        printer.setIgnoreComments(false);
    }

    interface MetadataPrettyPrinter { void setIgnoreComments(boolean skip); }
}
