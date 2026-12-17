public class EngineProcessTaintedTemplateAudit {
    public void bad(String taint) throws Exception {
        org.thymeleaf.TemplateEngine e = null;
        // ruleid: vygl.java.thymeleaf.engine-process-tainted-template-audit
        e.process(taint);
    }

    public void good() throws Exception {
        org.thymeleaf.TemplateEngine e = null;
        // ok: vygl.java.thymeleaf.engine-process-tainted-template-audit
        e.process("safe");
    }
}
