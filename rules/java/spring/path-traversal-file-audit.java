public class PathTraversalFileAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.spring.path-traversal-file-audit
        new java.io.File(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.spring.path-traversal-file-audit
        new java.io.File("safe");
    }
}
