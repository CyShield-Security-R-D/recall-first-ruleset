import org.thymeleaf.TemplateEngine;

public class SpelExpressionTaintedAudit {
    public void bad(String taint) throws Exception {
        org.springframework.expression.spel.standard.SpelExpressionParser sp = null;
        // ruleid: vygl.java.thymeleaf.spel-expression-tainted-audit
        sp.parseExpression(taint);
    }

    public void good() throws Exception {
        org.springframework.expression.spel.standard.SpelExpressionParser sp = null;
        // ok: vygl.java.thymeleaf.spel-expression-tainted-audit
        sp.parseExpression("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        org.springframework.expression.spel.standard.SpelExpressionParser sp = null;
        // ok: vygl.java.thymeleaf.spel-expression-tainted-audit
        sp.parseExpression(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        org.springframework.expression.spel.standard.SpelExpressionParser sp = null;
        // ruleid: vygl.java.thymeleaf.spel-expression-tainted-audit
        sp.parseExpression(hidden);
    }
}
