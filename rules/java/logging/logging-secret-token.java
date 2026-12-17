package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LoggingSecretToken {

    private static final Logger LOG = LoggerFactory.getLogger(LoggingSecretToken.class);

    public void apiKey(String apiKey) {
        // ruleid: vygl.java.logging.logging-secret-token
        LOG.info("Calling upstream with apiKey=" + apiKey);
    }

    public void bearer(String accessToken) {
        // ruleid: vygl.java.logging.logging-secret-token
        LOG.debug("Issued accessToken {}", accessToken);
    }

    public void privateKey(String privateKey) {
        // ruleid: vygl.java.logging.logging-secret-token
        LOG.error(privateKey);
    }

    public void clientSecret(String clientSecret) {
        // ruleid: vygl.java.logging.logging-secret-token
        LOG.warn("oauth client_secret=" + clientSecret + " configured");
    }

    public void safeMasked(String accessToken) {
        String last4 = accessToken.substring(accessToken.length() - 4);
        // ok: vygl.java.logging.logging-secret-token
        LOG.info("Issued token ending in ...{}", last4);
    }

    public void safeKeyName(String keyName) {
        // ok: vygl.java.logging.logging-secret-token
        LOG.info("Loaded key named {}", keyName);
    }
}
