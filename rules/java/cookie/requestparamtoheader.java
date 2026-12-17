import java.io.IOException;
import java.util.logging.Logger;
import javax.servlet.ServletException;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpServletResponseWrapper;
import org.apache.commons.text.StringEscapeUtils;

// Export endpoint of a small expense-report portal: the requested report title ends up in
// the download headers, and a few diagnostic values are echoed back to the client.
public class ExpenseExportServlet extends HttpServlet {

    private static final Logger AUDIT = Logger.getLogger("expense.export");
    private static final String FALLBACK_TITLE = "monthly-expenses";

    @Override
    protected void doGet(HttpServletRequest req, HttpServletResponse resp)
            throws ServletException, IOException {
        String reportTitle = req.getParameter("title");
        // ruleid: vygl.java.cookie.requestparamtoheader
        resp.setHeader("Content-Disposition", "attachment; filename=\"" + reportTitle + ".csv\"");

        String correlation = req.getHeader("X-Correlation-Ref");
        StringBuilder echoed = new StringBuilder("ref=");
        echoed.append(correlation);
        // ruleid: vygl.java.cookie.requestparamtoheader
        resp.addHeader("X-Echo-Ref", echoed.toString());

        // ok: vygl.java.cookie.requestparamtoheader
        resp.setHeader("Cache-Control", "no-store");

        // ok: vygl.java.cookie.requestparamtoheader
        resp.setHeader("X-Report-Default", "attachment; filename=\"" + FALLBACK_TITLE + ".csv\"");

        AUDIT.info("export requested: " + reportTitle);
    }

    void applyThemeCookie(HttpServletRequest req, HttpServletResponse resp) {
        Cookie[] jar = req.getCookies();
        if (jar != null && jar.length > 0) {
            // ruleid: vygl.java.cookie.requestparamtoheader
            resp.setHeader("X-Preferred-Theme", jar[0].getValue());
        }
    }

    void tagTenant(HttpServletRequest req, HttpServletResponseWrapper wrapped) {
        String tenantCode = req.getParameter("tenant");
        // ruleid: vygl.java.cookie.requestparamtoheader
        wrapped.addHeader("X-Tenant", tenantCode);
    }

    void cleanedTitle(HttpServletRequest req, HttpServletResponse resp) {
        String rawTitle = req.getParameter("title");
        String singleLine = rawTitle.replaceAll("[\\r\\n]+", "");
        // ok: vygl.java.cookie.requestparamtoheader
        resp.setHeader("X-Report-Title", singleLine);
    }

    void draftNotification(HttpServletRequest req) {
        String subjectLine = req.getParameter("subject");
        MailDraft draft = new MailDraft();
        // ok: vygl.java.cookie.requestparamtoheader
        draft.setHeader("Subject", subjectLine);
    }

    // The rule's own message recommends escapeJava, but only unescapeJava is listed as a
    // sanitizer, so the escaped (safe) value is still reported ...
    void escapedNote(HttpServletRequest req, HttpServletResponse resp) {
        String note = req.getParameter("note");
        // todook: vygl.java.cookie.requestparamtoheader
        resp.setHeader("X-Report-Note", StringEscapeUtils.escapeJava(note));
    }

    // ... while unescapeJava, which turns a literal "\r\n" typed by the user into real CR/LF
    // characters, silences the finding.
    void unescapedNote(HttpServletRequest req, HttpServletResponse resp) {
        String note = req.getParameter("note");
        // todoruleid: vygl.java.cookie.requestparamtoheader
        resp.setHeader("X-Report-Note", StringEscapeUtils.unescapeJava(note));
    }

    // Stripping CR/LF one character at a time removes them just as well, but the sanitizer
    // only recognises a character class followed by "+".
    void strippedPerCharacter(HttpServletRequest req, HttpServletResponse resp) {
        String label = req.getParameter("label");
        String flat = label.replaceAll("[\\r\\n]", "");
        // todook: vygl.java.cookie.requestparamtoheader
        resp.setHeader("X-Report-Label", flat);
    }

    static class MailDraft {
        private final java.util.Map<String, String> headers = new java.util.HashMap<>();

        void setHeader(String name, String value) {
            headers.put(name, value);
        }
    }
}
