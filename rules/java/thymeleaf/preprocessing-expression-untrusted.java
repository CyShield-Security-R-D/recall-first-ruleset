package com.example.thymeleaf;

import org.thymeleaf.TemplateEngine;
import org.thymeleaf.context.Context;
import org.thymeleaf.templateresolver.StringTemplateResolver;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class PreprocessingController {

    private final TemplateEngine engine = new TemplateEngine();

    @GetMapping("/pp1")
    public String pp1(@RequestParam String key) {
        engine.setTemplateResolver(new StringTemplateResolver());
        // ruleid: vygl.java.thymeleaf.preprocessing-expression-untrusted
        String tpl = "<p th:text=\"__${" + key + "}__\">x</p>";
        Context ctx = new Context();
        return engine.process(tpl, ctx);
    }

    @GetMapping("/pp2")
    public String pp2(@RequestParam String expr) {
        // ruleid: vygl.java.thymeleaf.preprocessing-expression-untrusted
        String tpl = expr + "}__\">x</p>";
        Context ctx = new Context();
        return engine.process(tpl, ctx);
    }

    @GetMapping("/safe")
    public String safe(@RequestParam String name) {
        Context ctx = new Context();
        ctx.setVariable("name", name);
        // ok: vygl.java.thymeleaf.preprocessing-expression-untrusted
        return engine.process("greeting", ctx);
    }
}
