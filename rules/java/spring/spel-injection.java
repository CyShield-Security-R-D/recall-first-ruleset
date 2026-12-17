package com.example.web;

import org.springframework.expression.Expression;
import org.springframework.expression.ExpressionParser;
import org.springframework.expression.spel.standard.SpelExpressionParser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
class RuleEngineController {

    private static final Expression PRECOMPILED =
            new SpelExpressionParser().parseExpression("balance > 100");

    @GetMapping("/eval")
    public Object eval(@RequestParam String expr) {
        ExpressionParser parser = new SpelExpressionParser();
        // ruleid: vygl.java.spring.spel-injection
        Expression e = parser.parseExpression(expr);
        return e.getValue();
    }

    @GetMapping("/eval-safe")
    public Object evalSafe(@RequestParam String expr) {
        // ok: vygl.java.spring.spel-injection
        return PRECOMPILED.getValue();
    }
}
