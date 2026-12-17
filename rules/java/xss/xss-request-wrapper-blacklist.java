package fixtures.forum;

import javax.servlet.http.HttpServletRequestWrapper;
import org.owasp.encoder.Encode;

public class PostSanitizingRequest extends HttpServletRequestWrapper {

    private static final java.util.regex.Pattern EVENT_HANDLERS = java.util.regex.Pattern.compile("(?i)on(click|load|error)\\s*=");

    public PostSanitizingRequest(javax.servlet.http.HttpServletRequest wrapped) {
        super(wrapped);
    }

    // Deleting "known bad" fragments is trivially bypassed (nesting, encodings, new vectors).
    @Override
    public String getParameter(String field) {
        String text = super.getParameter(field);
        if (text == null) {
            return null;
        }
        // ruleid: vygl.java.xss.xss-request-wrapper-blacklist
        text = text.replaceAll("(?i)<script.*?>", "");
        // ruleid: vygl.java.xss.xss-request-wrapper-blacklist
        text = EVENT_HANDLERS.matcher(text).replaceAll("");
        return text;
    }

    @Override
    public String getHeader(String headerName) {
        String headerValue = super.getHeader(headerName);
        // ruleid: vygl.java.xss.xss-request-wrapper-blacklist
        return headerValue.replaceAll("javascript:", "");
    }

    // Output encoding instead of pattern removal.
    public String getEncodedParameter(String field) {
        String text = super.getParameter(field);
        // ok: vygl.java.xss.xss-request-wrapper-blacklist
        text = Encode.forHtml(text);
        return text;
    }

    // Trimming and literal replacement are not regex blacklists.
    public String getTrimmedParameter(String field) {
        String text = super.getParameter(field);
        // ok: vygl.java.xss.xss-request-wrapper-blacklist
        text = text.trim();
        // ok: vygl.java.xss.xss-request-wrapper-blacklist
        return text.replace('\t', ' ');
    }
}
