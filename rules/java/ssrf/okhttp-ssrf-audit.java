public class OkhttpSsrfAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.ssrf.okhttp-ssrf-audit
        b.url(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.ssrf.okhttp-ssrf-audit
        b.url("safe");
    }
}
