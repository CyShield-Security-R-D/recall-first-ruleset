package logging;

import javax.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.apache.logging.log4j.LogManager;

public class LogInjectionUserInput {

    private static final Logger SLF4J = LoggerFactory.getLogger(LogInjectionUserInput.class);
    private static final org.apache.logging.log4j.Logger LOG4J = LogManager.getLogger(LogInjectionUserInput.class);

    public void slf4jConcat(HttpServletRequest req) {
        String user = req.getParameter("user");
        // ruleid: vygl.java.logging.log-injection-user-input
        SLF4J.info("Login attempt for user: " + user);
    }

    public void slf4jHeader(HttpServletRequest req) {
        String agent = req.getHeader("User-Agent");
        // ruleid: vygl.java.logging.log-injection-user-input
        SLF4J.warn("Suspicious agent {}", agent);
    }

    public void log4jError(HttpServletRequest req) {
        String q = req.getQueryString();
        // ruleid: vygl.java.logging.log-injection-user-input
        LOG4J.error("Failed query: " + q);
    }

    public void julLogger(HttpServletRequest req) {
        java.util.logging.Logger jul = java.util.logging.Logger.getGlobal();
        String name = req.getParameter("name");
        // ruleid: vygl.java.logging.log-injection-user-input
        jul.info("Processing " + name);
    }

    public void safeSanitized(HttpServletRequest req) {
        String user = req.getParameter("user");
        String clean = user.replaceAll("[\r\n]", "_");
        // ok: vygl.java.logging.log-injection-user-input
        SLF4J.info("Login attempt for user: " + clean);
    }

    public void safeConstant() {
        // ok: vygl.java.logging.log-injection-user-input
        SLF4J.info("Service started");
    }
}
