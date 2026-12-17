public class UnvalidatedRedirectParamAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.struts.unvalidated-redirect-param-audit
        res.sendRedirect(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.struts.unvalidated-redirect-param-audit
        res.sendRedirect("safe");
    }
}
