public class TemplateNameInjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.thymeleaf.template-name-injection-audit
        e.process(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.thymeleaf.template-name-injection-audit
        e.process("safe");
    }
}
