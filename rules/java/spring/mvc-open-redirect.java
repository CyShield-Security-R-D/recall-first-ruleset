package com.example.web;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import java.util.Map;

@Controller
class RedirectController {

    private static final Map<String, String> TARGETS =
            Map.of("home", "/home", "profile", "/user/profile");

    @GetMapping("/go")
    public String go(@RequestParam String next) {
        // ruleid: vygl.java.spring.mvc-open-redirect
        return "redirect:" + next;
    }

    @GetMapping("/go-safe")
    public String goSafe(@RequestParam String key) {
        String dest = TARGETS.getOrDefault(key, "/home");
        // ok: vygl.java.spring.mvc-open-redirect
        return "redirect:" + dest;
    }
}
