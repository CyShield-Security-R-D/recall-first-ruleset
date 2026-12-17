package com.example.web;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.client.RestTemplate;
import javax.servlet.http.HttpServletRequest;
import java.util.Set;

@RestController
class FetchController {

    private final RestTemplate rest = new RestTemplate();
    private static final Set<String> ALLOWED = Set.of("https://api.internal.example.com/status");

    @GetMapping("/fetch")
    public String fetch(@RequestParam String url) {
        // ruleid: vygl.java.spring.resttemplate-ssrf
        return rest.getForObject(url, String.class);
    }

    @GetMapping("/fetch2")
    public String fetch2(@RequestParam String url) {
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.getForEntity(url, String.class);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.postForObject(url, null, String.class);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.postForEntity(url, null, String.class);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.put(url, null);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.delete(url);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.patchForObject(url, null, String.class);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.headForHeaders(url);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        rest.optionsForAllow(url);
        // ruleid: vygl.java.spring.resttemplate-ssrf
        return rest.exchange(url, null, null, String.class).getBody();
    }

    @GetMapping("/fetch-path/{seg}")
    public String fetchPath(@PathVariable String seg) {
        // ruleid: vygl.java.spring.resttemplate-ssrf
        return rest.getForObject(seg, String.class);
    }

    public String fetchServlet(HttpServletRequest req) {
        String url = req.getHeader("X-Target");
        // ruleid: vygl.java.spring.resttemplate-ssrf
        return rest.getForObject(url, String.class);
    }

    public String fetchServletStream(HttpServletRequest req) throws Exception {
        String url = new String(req.getInputStream().readAllBytes());
        // ruleid: vygl.java.spring.resttemplate-ssrf
        return rest.getForObject(url, String.class);
    }

    @GetMapping("/fetch-safe")
    public String fetchSafe(@RequestParam String url) {
        if (!ALLOWED.contains(url)) {
            throw new IllegalArgumentException("not allowed");
        }
        // ok: vygl.java.spring.resttemplate-ssrf
        return rest.getForObject("https://api.internal.example.com/status", String.class);
    }
}
