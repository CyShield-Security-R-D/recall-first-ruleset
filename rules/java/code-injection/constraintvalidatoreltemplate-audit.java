public class ConstraintvalidatoreltemplateAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.code-injection.constraintvalidatoreltemplate-audit
        ctx.buildConstraintViolationWithTemplate(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.code-injection.constraintvalidatoreltemplate-audit
        ctx.buildConstraintViolationWithTemplate("safe");
    }
}
