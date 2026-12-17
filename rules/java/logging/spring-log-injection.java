package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class SpringLogInjection {

    private static final Logger LOG = LoggerFactory.getLogger(SpringLogInjection.class);

    @GetMapping("/search")
    public String search(@RequestParam String q) {
        // ruleid: vygl.java.logging.spring-log-injection
        LOG.info("search query: " + q);
        return "ok";
    }

    @GetMapping("/user/{id}")
    public String user(@PathVariable String id) {
        // ruleid: vygl.java.logging.spring-log-injection
        LOG.debug("lookup user {}", id);
        return "ok";
    }

    @GetMapping("/agent")
    public String agent(@RequestHeader("User-Agent") String ua) {
        // ruleid: vygl.java.logging.spring-log-injection
        LOG.warn("agent=" + ua);
        return "ok";
    }

    @GetMapping("/safe")
    public String safe(@RequestParam String type) {
        String label = "other";
        if ("a".equals(type)) {
            label = "alpha";
        }
        // ok: vygl.java.logging.spring-log-injection
        LOG.info("search type: {}", label);
        return "ok";
    }

    @GetMapping("/safe-const")
    public String safeConst() {
        // ok: vygl.java.logging.spring-log-injection
        LOG.info("search endpoint hit");
        return "ok";
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private String searchUnannotatedHelper(String q) {
        // ok: vygl.java.logging.spring-log-injection
        LOG.info("search query: " + q);
        return "ok";
    }
}
