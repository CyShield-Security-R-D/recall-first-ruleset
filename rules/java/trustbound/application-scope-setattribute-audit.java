public class ApplicationScopeSetattributeAudit {
    public void bad(String taint) throws Exception {
        javax.servlet.ServletContext app = null;
        // ruleid: vygl.java.trustbound.application-scope-setattribute-audit
        app.setAttribute(taint);
    }

    public void good() throws Exception {
        javax.servlet.ServletContext app = null;
        // ok: vygl.java.trustbound.application-scope-setattribute-audit
        app.setAttribute("safe");
    }
}
