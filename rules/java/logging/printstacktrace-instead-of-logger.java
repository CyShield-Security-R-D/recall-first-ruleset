package logging;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class PrintstacktraceInsteadOfLogger {

    private static final Logger LOG = LoggerFactory.getLogger(PrintstacktraceInsteadOfLogger.class);

    public void handle() {
        try {
            risky();
        } catch (Exception e) {
            // ruleid: vygl.java.logging.printstacktrace-instead-of-logger
            e.printStackTrace();
        }
    }

    public void nested() {
        try {
            risky();
        } catch (RuntimeException ex) {
            // ruleid: vygl.java.logging.printstacktrace-instead-of-logger
            ex.printStackTrace();
        }
    }

    public void safeLogger() {
        try {
            risky();
        } catch (Exception e) {
            // ok: vygl.java.logging.printstacktrace-instead-of-logger
            LOG.error("risky() failed", e);
        }
    }

    public void safePrintToWriter(java.io.PrintWriter w) {
        try {
            risky();
        } catch (Exception e) {
            // ok: vygl.java.logging.printstacktrace-instead-of-logger
            e.printStackTrace(w);
        }
    }

    private void risky() {
        throw new RuntimeException("boom");
    }
}
