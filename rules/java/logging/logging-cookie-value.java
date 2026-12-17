package logging;

import javax.servlet.http.Cookie;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LoggingCookieValue {

    private static final Logger LOG = LoggerFactory.getLogger(LoggingCookieValue.class);

    public void logValue(Cookie cookie) {
        // ruleid: vygl.java.logging.logging-cookie-value
        LOG.info("Session cookie value: " + cookie.getValue());
    }

    public void logValueParam(Cookie cookie) {
        String sid = cookie.getValue();
        // ruleid: vygl.java.logging.logging-cookie-value
        LOG.debug("sid={}", sid);
    }

    public void safeName(Cookie cookie) {
        // ok: vygl.java.logging.logging-cookie-value
        LOG.info("Received cookie named {}", cookie.getName());
    }

    public void safeRedacted(Cookie cookie) {
        boolean present = "SESSIONID".equals(cookie.getName());
        // ok: vygl.java.logging.logging-cookie-value
        LOG.info("Session cookie present: {}", present);
    }
}
