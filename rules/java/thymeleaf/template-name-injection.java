package com.example.thymeleaf;

import org.thymeleaf.TemplateEngine;
import org.thymeleaf.context.Context;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
public class TemplateNameController {

    private final TemplateEngine engine = new TemplateEngine();

    @GetMapping("/load")
    public String load(@RequestParam String name) {
        Context ctx = new Context();
        // ruleid: vygl.java.thymeleaf.template-name-injection
        return engine.process(name, ctx);
    }

    private static final Map<String, String> PAGES =
            Map.of("home", "home", "help", "help");

    @GetMapping("/safe")
    public String safe(@RequestParam String name) {
        Context ctx = new Context();
        // ok: vygl.java.thymeleaf.template-name-injection
        return engine.process(PAGES.getOrDefault(name, "home"), ctx);
    }
}
