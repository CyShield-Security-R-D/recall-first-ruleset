public class ResttemplateSsrfAudit {
    public void bad(String taint) throws Exception {
        org.springframework.web.client.RestTemplate rt = null;
        // ruleid: vygl.java.spring.resttemplate-ssrf-audit
        rt.getForObject(taint);
    }

    public void good() throws Exception {
        org.springframework.web.client.RestTemplate rt = null;
        // ok: vygl.java.spring.resttemplate-ssrf-audit
        rt.getForObject("safe");
    }
}
