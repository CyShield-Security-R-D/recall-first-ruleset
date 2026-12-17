package logging;

import javax.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class UserControlledFormatString {

    private static final Logger LOG = LoggerFactory.getLogger(UserControlledFormatString.class);

    public void formatAsPattern(HttpServletRequest req) {
        String tmpl = req.getParameter("template");
        // ruleid: vygl.java.logging.user-controlled-format-string
        LOG.info(tmpl, 1, 2);
    }

    public void formatHeader(HttpServletRequest req) {
        String fmt = req.getHeader("X-Log-Format");
        // ruleid: vygl.java.logging.user-controlled-format-string
        LOG.error(fmt, "context");
    }

    public void stringFormat(HttpServletRequest req) {
        String label = req.getParameter("label");
        // ruleid: vygl.java.logging.user-controlled-format-string
        String line = String.format(label, "ctx");
        LOG.warn(line);
    }

    public void safeConstantPattern(HttpServletRequest req) {
        String name = req.getParameter("name");
        // ok: vygl.java.logging.user-controlled-format-string
        LOG.info("Hello {}", name);
    }

    public void safeStringFormat(HttpServletRequest req) {
        String name = req.getParameter("name");
        // ok: vygl.java.logging.user-controlled-format-string
        String line = String.format("Hello %s", name);
        LOG.info(line);
    }
}
