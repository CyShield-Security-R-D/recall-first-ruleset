package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LoggingPii {

    private static final Logger LOG = LoggerFactory.getLogger(LoggingPii.class);

    public void ssn(String ssn) {
        // ruleid: vygl.java.logging.logging-pii
        LOG.info("Processing applicant ssn=" + ssn);
    }

    public void card(String cardNumber) {
        // ruleid: vygl.java.logging.logging-pii
        LOG.debug("Charging card {}", cardNumber);
    }

    public void cvv(String cvv) {
        // ruleid: vygl.java.logging.logging-pii
        LOG.warn(cvv);
    }

    public void dob(String dateOfBirth) {
        // ruleid: vygl.java.logging.logging-pii
        LOG.info("User dob=" + dateOfBirth + " verified");
    }

    public void safeMasked(String maskedCard) {
        // ok: vygl.java.logging.logging-pii
        LOG.info("Charged card ending {}", maskedCard);
    }

    public void safeUserId(long userId) {
        // ok: vygl.java.logging.logging-pii
        LOG.info("Processing user {}", userId);
    }
}
