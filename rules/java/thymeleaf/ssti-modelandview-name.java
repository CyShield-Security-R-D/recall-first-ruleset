package com.example.thymeleaf;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.ModelAndView;

import java.util.Map;

@Controller
public class MavController {

    @GetMapping("/m1")
    public ModelAndView m1(@RequestParam String tpl) {
        // ruleid: vygl.java.thymeleaf.ssti-modelandview-name
        return new ModelAndView(tpl);
    }

    @GetMapping("/m2")
    public ModelAndView m2(@RequestParam String tpl) {
        ModelAndView mav = new ModelAndView();
        // ruleid: vygl.java.thymeleaf.ssti-modelandview-name
        mav.setViewName(tpl);
        return mav;
    }

    private static final Map<String, String> VIEWS = Map.of("a", "page-a", "b", "page-b");

    @GetMapping("/safe")
    public ModelAndView safe(@RequestParam String tpl) {
        // ok: vygl.java.thymeleaf.ssti-modelandview-name
        return new ModelAndView(VIEWS.getOrDefault(tpl, "page-a"));
    }

    @GetMapping("/constant")
    public ModelAndView constant() {
        // ok: vygl.java.thymeleaf.ssti-modelandview-name
        return new ModelAndView("dashboard");
    }
}
