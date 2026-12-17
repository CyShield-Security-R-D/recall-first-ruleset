public class WebclientSsrfAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.spring.webclient-ssrf-audit
        wc.uri(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.spring.webclient-ssrf-audit
        wc.uri("safe");
    }
}
