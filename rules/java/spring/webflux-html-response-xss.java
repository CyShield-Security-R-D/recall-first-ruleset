package com.example.web;

import org.springframework.http.MediaType;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.reactive.function.BodyInserters;
import org.springframework.web.reactive.function.server.ServerRequest;
import org.springframework.web.reactive.function.server.ServerResponse;
import org.springframework.web.util.HtmlUtils;
import reactor.core.publisher.Mono;

@RestController
class WebFluxXss {

    public Mono<ServerResponse> greet(ServerRequest request) {
        String name = request.queryParam("name").orElse("");
        // ruleid: vygl.java.spring.webflux-html-response-xss
        return ServerResponse.ok().contentType(MediaType.TEXT_HTML)
                .bodyValue("<h1>Hello " + name + "</h1>");
    }

    public Mono<ServerResponse> greetInserter(ServerRequest request) {
        String name = request.pathVariable("name");
        // ruleid: vygl.java.spring.webflux-html-response-xss
        return ServerResponse.ok().contentType(MediaType.TEXT_HTML)
                .body(BodyInserters.fromValue("<p>" + name + "</p>"));
    }

    @GetMapping(value = "/anno", produces = "text/html")
    public Mono<ServerResponse> annotated(@RequestParam String name) {
        // ruleid: vygl.java.spring.webflux-html-response-xss
        return ServerResponse.ok().bodyValue("<div>" + name + "</div>");
    }

    public Mono<ServerResponse> safe(ServerRequest request) {
        String name = request.queryParam("name").orElse("");
        String safe = HtmlUtils.htmlEscape(name);
        // ok: vygl.java.spring.webflux-html-response-xss
        return ServerResponse.ok().contentType(MediaType.TEXT_HTML)
                .bodyValue("<h1>Hello " + safe + "</h1>");
    }

    public Mono<ServerResponse> staticPage(ServerRequest request) {
        // ok: vygl.java.spring.webflux-html-response-xss
        return ServerResponse.ok().contentType(MediaType.TEXT_HTML)
                .bodyValue("<h1>Welcome</h1>");
    }
}
