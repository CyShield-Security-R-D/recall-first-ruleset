package logging;

import javax.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LoggingAuthorizationHeader {

    private static final Logger LOG = LoggerFactory.getLogger(LoggingAuthorizationHeader.class);

    public void authHeader(HttpServletRequest req) {
        // ruleid: vygl.java.logging.logging-authorization-header
        LOG.info("Incoming auth: {}", req.getHeader("Authorization"));
    }

    public void cookieHeader(HttpServletRequest req) {
        // ruleid: vygl.java.logging.logging-authorization-header
        LOG.debug("Cookie header = " + req.getHeader("Cookie"));
    }

    public void apiKeyHeader(HttpServletRequest req) {
        // ruleid: vygl.java.logging.logging-authorization-header
        LOG.warn("key " + req.getHeader("X-API-Key") + " used");
    }

    public void safeOtherHeader(HttpServletRequest req) {
        // ok: vygl.java.logging.logging-authorization-header
        LOG.info("Accept header = {}", req.getHeader("Accept"));
    }

    public void safeRedacted(HttpServletRequest req) {
        boolean hasAuth = req.getHeader("Authorization") != null;
        // ok: vygl.java.logging.logging-authorization-header
        LOG.info("Authorization present: {}", hasAuth);
    }
}
