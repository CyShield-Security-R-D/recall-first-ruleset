public class XssreqparamtoservletwriterAudit {
    public void bad(String taint) throws Exception {
        javax.servlet.http.HttpServletResponse r = null;
        // ruleid: vygl.java.xss.xssreqparamtoservletwriter-audit
        r.getWriter().print(taint);
    }

    public void good() throws Exception {
        javax.servlet.http.HttpServletResponse r = null;
        // ok: vygl.java.xss.xssreqparamtoservletwriter-audit
        r.getWriter().print("safe");
    }
}
