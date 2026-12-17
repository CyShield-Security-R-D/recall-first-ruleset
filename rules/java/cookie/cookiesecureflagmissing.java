package helpdesk.session;

import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServletResponse;

public class TicketCookieFactory {

    void issueTracking(HttpServletResponse out, String ticketRef) {
        // ruleid: vygl.java.cookie.cookiesecureflagmissing
        Cookie tracking = new Cookie("ticket-ref", ticketRef);
        tracking.setHttpOnly(true);
        out.addCookie(tracking);
    }

    void issueInline(HttpServletResponse out, String agentId) {
        // ruleid: vygl.java.cookie.cookiesecureflagmissing
        out.addCookie(new jakarta.servlet.http.Cookie("agent", agentId));
    }

    void downgrade(Cookie existing) {
        // ruleid: vygl.java.cookie.cookiesecureflagmissing
        existing.setSecure(false);
    }

    void issueProtected(HttpServletResponse out, String token) {
        // ok: vygl.java.cookie.cookiesecureflagmissing
        Cookie auth = new Cookie("helpdesk-auth", token);
        auth.setPath("/desk");
        auth.setSecure(true);
        out.addCookie(auth);
    }

    void issueProtectedQualified(HttpServletResponse out, String token) {
        // ok: vygl.java.cookie.cookiesecureflagmissing
        jakarta.servlet.http.Cookie csrf = new jakarta.servlet.http.Cookie("csrf", token);
        csrf.setSecure(true);
    }

    void harden(Cookie existing) {
        // ok: vygl.java.cookie.cookiesecureflagmissing
        existing.setSecure(true);
    }
}
