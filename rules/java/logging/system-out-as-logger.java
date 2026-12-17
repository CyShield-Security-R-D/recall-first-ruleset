package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class SystemOutAsLogger {

    private static final Logger LOG = LoggerFactory.getLogger(SystemOutAsLogger.class);

    public void debugUser(String username, String token) {
        // ruleid: vygl.java.logging.system-out-as-logger
        System.out.println("Logged in user " + username + " token " + token);
    }

    public void debugError(Exception e) {
        // ruleid: vygl.java.logging.system-out-as-logger
        System.err.println("Failed: " + e.getMessage());
    }

    public void debugPrintf(int code) {
        // ruleid: vygl.java.logging.system-out-as-logger
        System.out.printf("status=%d%n", code);
    }

    public void safeLogger(String username) {
        // ok: vygl.java.logging.system-out-as-logger
        LOG.info("Logged in user {}", username);
    }

    public void safeEmptyLine() {
        // ok: vygl.java.logging.system-out-as-logger
        System.out.println();
    }
}
