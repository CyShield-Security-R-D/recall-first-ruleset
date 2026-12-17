package com.example.thymeleaf;

import org.thymeleaf.TemplateEngine;
import org.thymeleaf.context.Context;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class StringTemplateController {

    private final TemplateEngine engine = new TemplateEngine();

    @GetMapping("/render")
    public String render(@RequestParam String body) {
        Context ctx = new Context();
        // ruleid: vygl.java.thymeleaf.engine-process-tainted-template
        return engine.process(body, ctx);
    }

    @GetMapping("/greet")
    public String greet(@RequestParam String name) {
        Context ctx = new Context();
        ctx.setVariable("name", name);
        // ok: vygl.java.thymeleaf.engine-process-tainted-template
        return engine.process("greeting", ctx);
    }
}
