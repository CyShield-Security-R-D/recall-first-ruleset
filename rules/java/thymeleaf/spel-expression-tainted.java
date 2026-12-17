package com.example.thymeleaf;

import org.springframework.expression.Expression;
import org.springframework.expression.spel.standard.SpelExpressionParser;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class SpelController {

    private final SpelExpressionParser parser = new SpelExpressionParser();

    @GetMapping("/eval")
    public Object eval(@RequestParam String expr) {
        // ruleid: vygl.java.thymeleaf.spel-expression-tainted
        Expression e = parser.parseExpression(expr);
        return e.getValue();
    }

    @GetMapping("/safe")
    public Object safe(@RequestParam String name) {
        // ok: vygl.java.thymeleaf.spel-expression-tainted
        Expression e = parser.parseExpression("#root.length()");
        return e.getValue(name);
    }
}
