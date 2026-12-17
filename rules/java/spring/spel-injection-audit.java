import org.springframework.stereotype.Component;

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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        org.springframework.expression.ExpressionParser parser = null;
        // ok: vygl.java.spring.spel-injection-audit
        parser.parseExpression(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        org.springframework.expression.ExpressionParser parser = null;
        // ruleid: vygl.java.spring.spel-injection-audit
        parser.parseExpression(hidden);
    }
}
