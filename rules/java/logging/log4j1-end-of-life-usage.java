package logging;

// ruleid: vygl.java.logging.log4j1-end-of-life-usage
import org.apache.log4j.Logger;

public class Log4j1EndOfLifeUsage {

    // ruleid: vygl.java.logging.log4j1-end-of-life-usage
    private static final Logger LEGACY = Logger.getLogger(Log4j1EndOfLifeUsage.class);

    public void legacyManager() {
        // ruleid: vygl.java.logging.log4j1-end-of-life-usage
        org.apache.log4j.Logger l = org.apache.log4j.LogManager.getLogger("app");
        l.info("using legacy log4j 1.x");
    }

    public void jdbcAppender() {
        // ruleid: vygl.java.logging.log4j1-end-of-life-usage
        org.apache.log4j.jdbc.JDBCAppender appender = new org.apache.log4j.jdbc.JDBCAppender();
        appender.setSql("INSERT INTO logs VALUES('%m')");
    }

    public void modernLogger() {
        org.apache.logging.log4j.Logger log = org.apache.logging.log4j.LogManager.getLogger(Log4j1EndOfLifeUsage.class);
        // ok: vygl.java.logging.log4j1-end-of-life-usage
        log.info("using log4j 2.x");
    }
}
