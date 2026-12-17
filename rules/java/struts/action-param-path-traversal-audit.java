import com.opensymphony.xwork2.ActionSupport;

public class ActionParamPathTraversalAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.struts.action-param-path-traversal-audit
        new java.io.File(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.struts.action-param-path-traversal-audit
        new java.io.File("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        // ok: vygl.java.struts.action-param-path-traversal-audit
        new java.io.File(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        // ruleid: vygl.java.struts.action-param-path-traversal-audit
        new java.io.File(hidden);
    }
}
