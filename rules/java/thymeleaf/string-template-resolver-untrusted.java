package com.example.thymeleaf;

import org.thymeleaf.TemplateEngine;
import org.thymeleaf.context.Context;
import org.thymeleaf.templateresolver.StringTemplateResolver;
import org.thymeleaf.templateresolver.ClassLoaderTemplateResolver;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class ResolverController {

    @GetMapping("/inline")
    public String inline(@RequestParam String message) {
        TemplateEngine engine = new TemplateEngine();
        engine.setTemplateResolver(new StringTemplateResolver());
        Context ctx = new Context();
        // ruleid: vygl.java.thymeleaf.string-template-resolver-untrusted
        return engine.process(message, ctx);
    }

    @GetMapping("/safe")
    public String safe(@RequestParam String name) {
        TemplateEngine engine = new TemplateEngine();
        engine.setTemplateResolver(new ClassLoaderTemplateResolver());
        Context ctx = new Context();
        ctx.setVariable("name", name);
        // ok: vygl.java.thymeleaf.string-template-resolver-untrusted
        return engine.process("welcome", ctx);
    }
}
