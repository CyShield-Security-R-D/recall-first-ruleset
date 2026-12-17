package com.example.thymeleaf;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

@Controller
public class FragmentController {

    @GetMapping("/frag")
    public String frag(@RequestParam String fragment) {
        // ruleid: vygl.java.thymeleaf.fragment-selector-injection
        return "components/widgets :: " + fragment;
    }

    @GetMapping("/frag2")
    public String frag2(@RequestParam String tpl) {
        // ruleid: vygl.java.thymeleaf.fragment-selector-injection
        return tpl + " :: content";
    }

    @GetMapping("/safe")
    public String safe(@RequestParam String which) {
        if ("header".equals(which)) {
            // ok: vygl.java.thymeleaf.fragment-selector-injection
            return "layout :: header";
        }
        // ok: vygl.java.thymeleaf.fragment-selector-injection
        return "layout :: footer";
    }
}
