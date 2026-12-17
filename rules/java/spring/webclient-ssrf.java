package com.example.web;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.reactive.function.client.WebClient;
import reactor.core.publisher.Mono;
import java.util.Set;

@RestController
class ProxyController {

    private final WebClient client = WebClient.create();
    private static final Set<String> ALLOWED = Set.of("https://svc.internal/health");

    @GetMapping("/proxy")
    public Mono<String> proxy(@RequestParam String target) {
        // ruleid: vygl.java.spring.webclient-ssrf
        return client.get().uri(target).retrieve().bodyToMono(String.class);
    }

    @GetMapping("/proxy-post")
    public Mono<String> proxyPost(@RequestParam String target) {
        // ruleid: vygl.java.spring.webclient-ssrf
        return client.post().uri(target).retrieve().bodyToMono(String.class);
    }

    @GetMapping("/proxy-path/{seg}")
    public Mono<String> proxyPath(@PathVariable String seg) {
        // ruleid: vygl.java.spring.webclient-ssrf
        return client.get().uri(seg).retrieve().bodyToMono(String.class);
    }

    @GetMapping("/proxy-create")
    public Mono<String> proxyCreate(@RequestParam String base) {
        // ruleid: vygl.java.spring.webclient-ssrf
        WebClient c = WebClient.create(base);
        return c.get().retrieve().bodyToMono(String.class);
    }

    @GetMapping("/proxy-baseurl")
    public Mono<String> proxyBaseUrl(@RequestParam String base) {
        // ruleid: vygl.java.spring.webclient-ssrf
        WebClient c = WebClient.builder().baseUrl(base).build();
        return c.get().retrieve().bodyToMono(String.class);
    }

    @GetMapping("/proxy-safe")
    public Mono<String> proxySafe(@RequestParam String target) {
        if (ALLOWED.contains(target)) {
            // ok: vygl.java.spring.webclient-ssrf
            return client.get().uri(target).retrieve().bodyToMono(String.class);
        }
        return Mono.error(new IllegalArgumentException("blocked"));
    }
}
