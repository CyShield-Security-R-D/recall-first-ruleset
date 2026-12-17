public class SpelInjectionAudit {
    public void bad(String taint) throws Exception {
        org.springframework.expression.ExpressionParser parser = null;
        // ruleid: vygl.java.spring.spel-injection-audit
        parser.parseExpression(taint);
    }

    public void good() throws Exception {
        org.springframework.expression.ExpressionParser parser = null;
        // ok: vygl.java.spring.spel-injection-audit
        parser.parseExpression("safe");
    }
}
