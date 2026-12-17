public class RestclientSsrfAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.spring.restclient-ssrf-audit
        rc.uri(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.spring.restclient-ssrf-audit
        rc.uri("safe");
    }
}
