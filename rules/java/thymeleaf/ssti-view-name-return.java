package com.example.thymeleaf;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.Map;

@Controller
public class ViewNameController {

    @GetMapping("/page")
    public String page(@RequestParam String view, Model model) {
        // ruleid: vygl.java.thymeleaf.ssti-view-name-return
        return view;
    }

    @GetMapping("/profile/{section}")
    public String profile(@PathVariable String section, Model model) {
        // ruleid: vygl.java.thymeleaf.ssti-view-name-return
        return "user/" + section;
    }

    private static final Map<String, String> ALLOWED = Map.of(
            "home", "pages/home",
            "about", "pages/about");

    @GetMapping("/safe")
    public String safe(@RequestParam String view) {
        // ok: vygl.java.thymeleaf.ssti-view-name-return
        return ALLOWED.getOrDefault(view, "pages/home");
    }

    @GetMapping("/constant")
    public String constant() {
        // ok: vygl.java.thymeleaf.ssti-view-name-return
        return "pages/dashboard";
    }
}
