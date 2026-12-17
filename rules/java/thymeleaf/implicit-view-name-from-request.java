package com.example.thymeleaf;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.HashMap;
import java.util.Map;

@Controller
public class ImplicitViewController {

    // ruleid: vygl.java.thymeleaf.implicit-view-name-from-request
    @GetMapping("/path1")
    public void path1(@RequestParam String q) {
        // no explicit view -> view name derived from URI
    }

    // ruleid: vygl.java.thymeleaf.implicit-view-name-from-request
    @RequestMapping("/path2")
    public Map<String, Object> path2() {
        return new HashMap<>();
    }

    // ok: vygl.java.thymeleaf.implicit-view-name-from-request
    @GetMapping("/explicit")
    public String explicit(Model model) {
        model.addAttribute("ok", true);
        return "dashboard";
    }
}
