package fixtures.helpdesk;

import java.util.logging.Logger;
import javax.servlet.http.HttpServletRequest;

public class TicketSearchServlet extends javax.servlet.http.HttpServlet {

    private static final Logger AUDIT = Logger.getLogger("helpdesk.audit");

    @Override
    protected void doGet(HttpServletRequest inbound, javax.servlet.http.HttpServletResponse outbound) {
        String phrase = inbound.getParameter("phrase");
        // ruleid: vygl.java.logging.jul-crlf-injection-logs
        AUDIT.info("ticket search for phrase " + phrase);

        String agent = inbound.getHeader("User-Agent");
        // ruleid: vygl.java.logging.jul-crlf-injection-logs
        AUDIT.log(java.util.logging.Level.FINE, "client software: {0}", agent);

        StringBuilder trail = new StringBuilder("visited ");
        trail.append(inbound.getRequestURI());
        // ruleid: vygl.java.logging.jul-crlf-injection-logs
        AUDIT.warning(trail.toString());
    }

    @Override
    protected void doPost(HttpServletRequest inbound, javax.servlet.http.HttpServletResponse outbound) {
        // Line breaks removed before the value reaches the log file.
        String subject = inbound.getParameter("subject").replaceAll("[\r\n]", "_");
        // ok: vygl.java.logging.jul-crlf-injection-logs
        AUDIT.info("new ticket with subject " + subject);

        // A parsed number cannot carry control characters.
        int priority = Integer.parseInt(inbound.getParameter("priority"));
        // ok: vygl.java.logging.jul-crlf-injection-logs
        AUDIT.log(java.util.logging.Level.INFO, "priority set to {0}", priority);

        // Nothing request-derived in the message.
        // ok: vygl.java.logging.jul-crlf-injection-logs
        AUDIT.fine("ticket form submitted via " + inbound.getMethod());
    }
}
