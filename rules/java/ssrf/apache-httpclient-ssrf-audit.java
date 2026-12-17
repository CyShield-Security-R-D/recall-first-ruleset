public class ApacheHttpclientSsrfAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.ssrf.apache-httpclient-ssrf-audit
        new HttpGet(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.ssrf.apache-httpclient-ssrf-audit
        new HttpGet("safe");
    }
}
