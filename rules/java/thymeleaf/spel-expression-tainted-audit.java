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
}
