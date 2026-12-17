package com.example.thymeleaf;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.servlet.ModelAndView;

@Controller
public class ForwardController {

    @GetMapping("/f1")
    public String f1(@RequestParam String dest) {
        // ruleid: vygl.java.thymeleaf.forward-prefix-injection
        return "forward:" + dest;
    }

    @GetMapping("/f2")
    public ModelAndView f2(@RequestParam String dest) {
        ModelAndView mav = new ModelAndView();
        // ruleid: vygl.java.thymeleaf.forward-prefix-injection
        mav.setViewName("redirect:" + dest);
        return mav;
    }

    @GetMapping("/f3")
    public ModelAndView f3(@RequestParam String dest) {
        // ruleid: vygl.java.thymeleaf.forward-prefix-injection
        return new ModelAndView("forward:" + dest);
    }

    @GetMapping("/safe")
    public String safe() {
        // ok: vygl.java.thymeleaf.forward-prefix-injection
        return "forward:/internal/dashboard";
    }
}
