package com.example.web;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.ResponseBody;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.util.HtmlUtils;

@RestController
class GreetController {

    @GetMapping(value = "/greet", produces = "text/html")
    @ResponseBody
    public String greet(@RequestParam String name) {
        // ruleid: vygl.java.spring.responsebody-xss
        return "<h1>Hello " + name + "</h1>";
    }

    @GetMapping(value = "/greet-path", produces = "text/html")
    @ResponseBody
    public String greetPath(@PathVariable String id) {
        String html = "<div>" + id + "</div>";
        // ruleid: vygl.java.spring.responsebody-xss
        return html;
    }

    @GetMapping(value = "/greet-header", produces = "text/html")
    @ResponseBody
    public String greetHeader(@RequestHeader("X-Name") String name) {
        // ruleid: vygl.java.spring.responsebody-xss
        return "<p>" + name + "</p>";
    }

    @GetMapping(value = "/greet-entity", produces = "text/html")
    @ResponseBody
    public ResponseEntity<String> greetEntity(@RequestParam String name) {
        // ruleid: vygl.java.spring.responsebody-xss
        return ResponseEntity.ok("<h1>" + name + "</h1>");
    }

    @GetMapping(value = "/greet-entity-body", produces = "text/html")
    @ResponseBody
    public ResponseEntity<String> greetEntityBody(@RequestParam String name) {
        // ruleid: vygl.java.spring.responsebody-xss
        return ResponseEntity.ok().body("<h1>" + name + "</h1>");
    }

    @GetMapping(value = "/greet-safe", produces = "text/html")
    @ResponseBody
    public String greetSafe(@RequestParam String name) {
        String safe = HtmlUtils.htmlEscape(name);
        // ok: vygl.java.spring.responsebody-xss
        return "<h1>Hello " + safe + "</h1>";
    }

    @GetMapping(value = "/static", produces = "text/html")
    @ResponseBody
    public String staticPage() {
        // ok: vygl.java.spring.responsebody-xss
        return "<h1>Welcome</h1>";
    }
}
