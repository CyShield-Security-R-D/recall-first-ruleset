package logging;

import javax.servlet.http.HttpServletRequest;
import org.slf4j.MDC;
import org.apache.logging.log4j.ThreadContext;

public class MdcUserControlledInput {

    public void mdcValue(HttpServletRequest req) {
        String user = req.getParameter("user");
        // ruleid: vygl.java.logging.mdc-user-controlled-input
        MDC.put("user", user);
    }

    public void mdcKey(HttpServletRequest req) {
        String key = req.getHeader("X-Trace-Key");
        // ruleid: vygl.java.logging.mdc-user-controlled-input
        MDC.put(key, "1");
    }

    public void threadContext(HttpServletRequest req) {
        String ip = req.getHeader("X-Forwarded-For");
        // ruleid: vygl.java.logging.mdc-user-controlled-input
        ThreadContext.put("clientIp", ip);
    }

    public void safeSanitized(HttpServletRequest req) {
        String user = req.getParameter("user");
        String clean = user.replaceAll("[\r\n]", "_");
        // ok: vygl.java.logging.mdc-user-controlled-input
        MDC.put("user", clean);
    }

    public void safeConstant() {
        // ok: vygl.java.logging.mdc-user-controlled-input
        MDC.put("phase", "startup");
    }
}
