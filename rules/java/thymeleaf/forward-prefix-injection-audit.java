public class ForwardPrefixInjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.thymeleaf.forward-prefix-injection-audit
        mav.setViewName("forward:" + taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.thymeleaf.forward-prefix-injection-audit
        mav.setViewName("forward:" + "safe");
    }
}
