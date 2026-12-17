package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class SwallowedExceptionNoLogging {

    private static final Logger LOG = LoggerFactory.getLogger(SwallowedExceptionNoLogging.class);

    public void verify(String token) {
        // ruleid: vygl.java.logging.swallowed-exception-no-logging
        try {
            checkSignature(token);
        } catch (SecurityException e) {
        }
    }

    public void parse(String input) {
        // ruleid: vygl.java.logging.swallowed-exception-no-logging
        try {
            Integer.parseInt(input);
        } catch (NumberFormatException e) {
        }
    }

    public void safeLogged(String token) {
        // ok: vygl.java.logging.swallowed-exception-no-logging
        try {
            checkSignature(token);
        } catch (SecurityException e) {
            LOG.warn("signature check failed", e);
        }
    }

    private void checkSignature(String token) {
        throw new SecurityException("bad");
    }
}
