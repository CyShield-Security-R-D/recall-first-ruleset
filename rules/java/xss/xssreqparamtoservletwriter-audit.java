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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        javax.servlet.http.HttpServletResponse r = null;
        // ok: vygl.java.xss.xssreqparamtoservletwriter-audit
        r.getWriter().print(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        javax.servlet.http.HttpServletResponse r = null;
        // ruleid: vygl.java.xss.xssreqparamtoservletwriter-audit
        r.getWriter().print(hidden);
    }
}
