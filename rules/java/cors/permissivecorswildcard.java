package inventory.api;

import javax.servlet.http.*;
import org.springframework.http.*;

public class StockLevelEndpoint {

    private static final java.util.Set<String> PARTNERS =
            java.util.Set.of("https://warehouse.example.org", "https://pos.example.org");

    void listAll(HttpServletResponse reply) {
        reply.setStatus(200);
        // ruleid: vygl.java.cors.permissivecorswildcard
        reply.setHeader("access-control-allow-origin", "*");
    }

    void listSandboxed(HttpServletResponse reply) {
        // ruleid: vygl.java.cors.permissivecorswildcard
        reply.addHeader("Access-Control-Allow-Origin", "NULL");
    }

    ResponseEntity<String> summary(HttpHeaders extra) {
        // ruleid: vygl.java.cors.permissivecorswildcard
        extra.add("Access-Control-Allow-Origin", "*.example.org");
        // ruleid: vygl.java.cors.permissivecorswildcard
        return ResponseEntity.ok().header("ACCESS-CONTROL-ALLOW-ORIGIN", "*").body("{\"items\":[]}");
    }

    void listForPartner(HttpServletRequest call, HttpServletResponse reply) {
        String caller = call.getHeader("Origin");
        if (PARTNERS.contains(caller)) {
            // ok: vygl.java.cors.permissivecorswildcard
            reply.setHeader("Access-Control-Allow-Origin", caller);
        }
    }

    void listForPos(HttpServletResponse reply) {
        // ok: vygl.java.cors.permissivecorswildcard
        reply.setHeader("Access-Control-Allow-Origin", "https://pos.example.org");
        // ok: vygl.java.cors.permissivecorswildcard
        reply.setHeader("Access-Control-Allow-Methods", "*");
    }
}
