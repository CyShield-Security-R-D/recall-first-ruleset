package logging;

import java.io.BufferedReader;
import java.util.Map;
import javax.servlet.http.HttpServletRequest;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public class LoggingRequestBody {

    private static final Logger LOG = LoggerFactory.getLogger(LoggingRequestBody.class);

    public void logBody(HttpServletRequest req) throws Exception {
        BufferedReader reader = req.getReader();
        String body = reader.readLine();
        // ruleid: vygl.java.logging.logging-request-body
        LOG.info("Request body: " + body);
    }

    public void logParamMap(HttpServletRequest req) {
        Map<String, String[]> params = req.getParameterMap();
        // ruleid: vygl.java.logging.logging-request-body
        LOG.debug("All params: {}", params);
    }

    public void safeFieldOnly(HttpServletRequest req) {
        String action = req.getParameter("action");
        // ok: vygl.java.logging.logging-request-body
        LOG.info("Received body, length tracked");
    }

    public void safeCount(HttpServletRequest req) {
        int contentLength = req.getContentLength();
        // ok: vygl.java.logging.logging-request-body
        LOG.info("Request body bytes: {}", contentLength);
    }
}
