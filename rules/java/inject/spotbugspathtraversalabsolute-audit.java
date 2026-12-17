public class SpotbugspathtraversalabsoluteAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.inject.spotbugspathtraversalabsolute-audit
        new java.io.FileReader(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.inject.spotbugspathtraversalabsolute-audit
        new java.io.FileReader("safe");
    }
}
