import org.thymeleaf.TemplateEngine;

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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        org.thymeleaf.TemplateEngine e = null;
        // ok: vygl.java.thymeleaf.engine-process-tainted-template-audit
        e.process(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        org.thymeleaf.TemplateEngine e = null;
        // ruleid: vygl.java.thymeleaf.engine-process-tainted-template-audit
        e.process(hidden);
    }
}
