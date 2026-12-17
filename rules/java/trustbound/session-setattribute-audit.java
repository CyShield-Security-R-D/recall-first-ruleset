public class SessionSetattributeAudit {
    public void bad(String taint) throws Exception {
        javax.servlet.http.HttpSession s = null;
        // ruleid: vygl.java.trustbound.session-setattribute-audit
        s.setAttribute(taint);
    }

    public void good() throws Exception {
        javax.servlet.http.HttpSession s = null;
        // ok: vygl.java.trustbound.session-setattribute-audit
        s.setAttribute("safe");
    }
}
