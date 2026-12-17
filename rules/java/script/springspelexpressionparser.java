package fixtures.rules;

import org.springframework.expression.ExpressionParser;
import org.springframework.expression.spel.standard.SpelExpressionParser;

public class AlertRuleCompiler {

    private final SpelExpressionParser spel = new SpelExpressionParser();

    // Rule text typed by a dashboard user is compiled as SpEL.
    public void compileUserRule(String ruleText) {
        // ruleid: vygl.java.script.springspelexpressionparser
        spel.parseExpression(ruleText);
    }

    // Through the interface type and the raw variant.
    public void compileStoredRule(ExpressionParser anyParser, AlertRule stored) {
        // ruleid: vygl.java.script.springspelexpressionparser
        anyParser.parseExpression(stored.condition());
        // ruleid: vygl.java.script.springspelexpressionparser
        spel.parseRaw("#root.level > " + stored.threshold());
    }

    // Constant expressions written by the developers.
    public void compileDefaults(ExpressionParser anyParser) {
        // ok: vygl.java.script.springspelexpressionparser
        spel.parseExpression("level == 'CRITICAL'");
        // ok: vygl.java.script.springspelexpressionparser
        anyParser.parseExpression("payload.size() > 0");
    }

    // A home-grown parser with the same method name is out of scope.
    public void compileWithOwnGrammar(MiniGrammar grammar, String ruleText) {
        // ok: vygl.java.script.springspelexpressionparser
        grammar.parseExpression(ruleText);
    }

    interface AlertRule { String condition(); int threshold(); }
    interface MiniGrammar { Object parseExpression(String text); }
}
