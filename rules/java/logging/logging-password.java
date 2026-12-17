package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LoggingPassword {

    private static final Logger LOG = LoggerFactory.getLogger(LoggingPassword.class);

    public void loginConcat(String username, String password) {
        // ruleid: vygl.java.logging.logging-password
        LOG.info("Authenticating " + username + " with password " + password);
    }

    public void loginArg(String pwd) {
        // ruleid: vygl.java.logging.logging-password
        LOG.debug("Received credential {}", pwd);
    }

    public void dumpSecret(String dbSecret) {
        // ruleid: vygl.java.logging.logging-password
        LOG.error("Connecting with secret=" + dbSecret);
    }

    public void passphrase(String passphrase) {
        // ruleid: vygl.java.logging.logging-password
        LOG.warn(passphrase);
    }

    public void safeRedacted(String password) {
        // ok: vygl.java.logging.logging-password
        LOG.info("Authenticating user, password=[REDACTED]");
    }

    public void safeUsername(String username) {
        // ok: vygl.java.logging.logging-password
        LOG.info("Authenticating {}", username);
    }

    public void safeFieldLabel() {
        // ok: vygl.java.logging.logging-password
        LOG.debug("Rendering passwordField widget");
    }
}
