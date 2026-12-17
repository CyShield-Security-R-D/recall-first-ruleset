package com.example.thymeleaf;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

import java.util.Set;

@Controller
public class LinkController {

    @GetMapping("/next")
    public String next(@RequestParam String next, Model model) {
        // ruleid: vygl.java.thymeleaf.link-url-untrusted-scheme
        model.addAttribute("nextUrl", next);
        return "page";
    }

    @GetMapping("/profile-link")
    public String profileLink(@RequestParam String site, Model model) {
        // ruleid: vygl.java.thymeleaf.link-url-untrusted-scheme
        model.addAttribute("websiteHref", site);
        return "profile";
    }

    @GetMapping("/named-link")
    public String namedLink(@RequestParam("next") String next, Model model) {
        // ruleid: vygl.java.thymeleaf.link-url-untrusted-scheme
        model.addAttribute("nextUrl", next);
        return "page";
    }

    private static final Set<String> ALLOW = Set.of("/home", "/dashboard");

    @GetMapping("/safe")
    public String safe(@RequestParam String next, Model model) {
        String url = "/home";
        if (ALLOW.contains(next)) {
            url = "/dashboard";
        }
        // ok: vygl.java.thymeleaf.link-url-untrusted-scheme
        model.addAttribute("nextUrl", url);
        return "page";
    }

    @GetMapping("/plain")
    public String plain(@RequestParam String title, Model model) {
        // ok: vygl.java.thymeleaf.link-url-untrusted-scheme
        model.addAttribute("title", title);
        return "page";
    }
}
