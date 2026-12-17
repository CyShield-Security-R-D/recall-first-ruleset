public class ActionParamPathTraversalAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.struts.action-param-path-traversal-audit
        new java.io.File(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.struts.action-param-path-traversal-audit
        new java.io.File("safe");
    }
}
