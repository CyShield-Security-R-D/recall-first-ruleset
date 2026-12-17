public class SstiModelandviewNameAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.thymeleaf.ssti-modelandview-name-audit
        new org.springframework.web.servlet.ModelAndView(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.thymeleaf.ssti-modelandview-name-audit
        new org.springframework.web.servlet.ModelAndView("safe");
    }
}
