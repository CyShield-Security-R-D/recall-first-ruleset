package logging;

import javax.servlet.http.HttpServletRequest;
import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

public class Log4j2UserInputMessageLog4shell {

    private static final Logger LOG = LogManager.getLogger(Log4j2UserInputMessageLog4shell.class);

    public void logUserAgent(HttpServletRequest req) {
        String agent = req.getHeader("User-Agent");
        // ruleid: vygl.java.logging.log4j2-user-input-message-log4shell
        LOG.info("Request from agent: {}", agent);
    }

    public void logForwardedFor(HttpServletRequest req) {
        String ip = req.getHeader("X-Forwarded-For");
        // ruleid: vygl.java.logging.log4j2-user-input-message-log4shell
        LOG.error("Blocked source " + ip);
    }

    public void logParam(HttpServletRequest req) {
        String search = req.getParameter("q");
        // ruleid: vygl.java.logging.log4j2-user-input-message-log4shell
        LOG.debug("Search term {}", search);
    }

    public void safeConstant() {
        // ok: vygl.java.logging.log4j2-user-input-message-log4shell
        LOG.info("Health check OK");
    }

    public void safeInternal(int count) {
        // ok: vygl.java.logging.log4j2-user-input-message-log4shell
        LOG.info("Processed {} records", count);
    }
}
