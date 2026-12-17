package com.example.thymeleaf;

import javax.servlet.http.HttpServletRequest;
import org.thymeleaf.TemplateEngine;
import org.thymeleaf.context.WebContext;

public class ServletRenderer {

    private final TemplateEngine engine = new TemplateEngine();

    public String render(HttpServletRequest request, WebContext ctx) {
        String tpl = request.getParameter("tpl");
        // ruleid: vygl.java.thymeleaf.servlet-request-to-process
        return engine.process(tpl, ctx);
    }

    public String renderHeader(HttpServletRequest request, WebContext ctx) {
        String body = request.getHeader("X-Template");
        // ruleid: vygl.java.thymeleaf.servlet-request-to-process
        return engine.process(body, ctx);
    }

    public String renderSafe(HttpServletRequest request, WebContext ctx) {
        ctx.setVariable("name", request.getParameter("name"));
        // ok: vygl.java.thymeleaf.servlet-request-to-process
        return engine.process("home", ctx);
    }
}
