package com.example.web;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.RestClient;
import javax.servlet.http.HttpServletRequest;
import java.util.Set;

@RestController
class RestClientController {

    private final RestClient client = RestClient.create();
    private static final Set<String> ALLOWED = Set.of("https://svc.internal/health");

    @GetMapping("/rc-get")
    public String get(@RequestParam String url) {
        // ruleid: vygl.java.spring.restclient-ssrf
        return client.get().uri(url).retrieve().body(String.class);
    }

    @GetMapping("/rc-post")
    public String post(@RequestParam String url) {
        // ruleid: vygl.java.spring.restclient-ssrf
        return client.post().uri(url).retrieve().body(String.class);
    }

    @GetMapping("/rc-path/{seg}")
    public String path(@PathVariable String seg) {
        // ruleid: vygl.java.spring.restclient-ssrf
        return client.get().uri(seg).retrieve().body(String.class);
    }

    @GetMapping("/rc-create")
    public String create(@RequestParam String base) {
        // ruleid: vygl.java.spring.restclient-ssrf
        RestClient c = RestClient.create(base);
        return c.get().retrieve().body(String.class);
    }

    public String servlet(HttpServletRequest req) {
        String url = req.getHeader("X-Target");
        // ruleid: vygl.java.spring.restclient-ssrf
        return client.get().uri(url).retrieve().body(String.class);
    }

    @GetMapping("/rc-safe")
    public String safe(@RequestParam String url) {
        if (ALLOWED.contains(url)) {
            // ok: vygl.java.spring.restclient-ssrf
            return client.get().uri(url).retrieve().body(String.class);
        }
        throw new IllegalArgumentException("blocked");
    }
}
