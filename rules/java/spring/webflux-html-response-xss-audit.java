public class WebfluxHtmlResponseXssAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.spring.webflux-html-response-xss-audit
        resp.bodyValue(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.spring.webflux-html-response-xss-audit
        resp.bodyValue("safe");
    }
}
