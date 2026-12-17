package com.example.thymeleaf;

import org.owasp.html.PolicyFactory;
import org.owasp.html.Sanitizers;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

@Controller
public class UtextController {

    @GetMapping("/comment")
    public String comment(@RequestParam String comment, Model model) {
        String html = "<div class='comment'>" + comment + "</div>";
        // ruleid: vygl.java.thymeleaf.utext-unescaped-html-model
        model.addAttribute("commentHtml", html);
        return "comment";
    }

    @GetMapping("/bio")
    public String bio(@RequestParam String bio, Model model) {
        StringBuilder sb = new StringBuilder("<p>");
        sb.append(bio);
        sb.append("</p>");
        // ruleid: vygl.java.thymeleaf.utext-unescaped-html-model
        model.addAttribute("bioHtml", sb.toString());
        return "bio";
    }

    @GetMapping("/named")
    public String named(@RequestParam("comment") String comment, Model model) {
        String html = "<div>" + comment + "</div>";
        // ruleid: vygl.java.thymeleaf.utext-unescaped-html-model
        model.addAttribute("commentHtml", html);
        return "comment";
    }

    private static final PolicyFactory POLICY = Sanitizers.FORMATTING;

    @GetMapping("/safe")
    public String safe(@RequestParam String comment, Model model) {
        String clean = POLICY.sanitize(comment);
        // ok: vygl.java.thymeleaf.utext-unescaped-html-model
        model.addAttribute("commentHtml", clean);
        return "comment";
    }

    @GetMapping("/plain")
    public String plain(@RequestParam String name, Model model) {
        // ok: vygl.java.thymeleaf.utext-unescaped-html-model
        model.addAttribute("name", name);
        return "hello";
    }
}
