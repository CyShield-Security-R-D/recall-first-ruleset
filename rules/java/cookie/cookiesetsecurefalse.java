package forum.auth;

import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServletResponse;

public class RememberMeService {

    private final boolean tlsOnly;

    RememberMeService(boolean tlsOnly) {
        this.tlsOnly = tlsOnly;
    }

    void writeLegacy(HttpServletResponse resp, String series) {
        Cookie remember = new Cookie("remember-me", series);
        // ruleid: vygl.java.cookie.cookiesetsecurefalse
        remember.setSecure(false);
        resp.addCookie(remember);
    }

    void writeBoxed(HttpServletResponse resp, String series) {
        Cookie remember = new Cookie("remember-me", series);
        remember.setMaxAge(1209600);
        // ruleid: vygl.java.cookie.cookiesetsecurefalse
        remember.setSecure(Boolean.FALSE);
        resp.addCookie(remember);
    }

    void writeStrict(HttpServletResponse resp, String series) {
        Cookie remember = new Cookie("remember-me", series);
        // ok: vygl.java.cookie.cookiesetsecurefalse
        remember.setSecure(true);
        resp.addCookie(remember);
    }

    void writeConfigured(HttpServletResponse resp, String series) {
        Cookie remember = new Cookie("remember-me", series);
        // ok: vygl.java.cookie.cookiesetsecurefalse
        remember.setSecure(tlsOnly);
        // ok: vygl.java.cookie.cookiesetsecurefalse
        remember.setHttpOnly(false);
        resp.addCookie(remember);
    }
}
