package portal.web;

public class ThemePreferenceWriter {

    public void rememberTheme(javax.servlet.http.HttpServletResponse reply, String theme) {
        // ruleid: vygl.java.cookie.cookieinsecure
        javax.servlet.http.Cookie themeCookie = new javax.servlet.http.Cookie("ui-theme", theme);
        themeCookie.setPath("/portal");
        reply.addCookie(themeCookie);
    }

    public void rememberLocale(jakarta.servlet.http.HttpServletResponse reply, String locale) {
        // ruleid: vygl.java.cookie.cookieinsecure
        jakarta.servlet.http.Cookie localeCookie = new jakarta.servlet.http.Cookie("locale", locale);
        localeCookie.setSecure(false);
        localeCookie.setMaxAge(86400);
        reply.addCookie(localeCookie);
    }

    public void rememberBasket(javax.servlet.http.HttpServletResponse reply, String basketId) {
        // ok: vygl.java.cookie.cookieinsecure
        javax.servlet.http.Cookie basket = new javax.servlet.http.Cookie("basket", basketId);
        basket.setHttpOnly(true);
        basket.setSecure(true);
        reply.addCookie(basket);
    }

    public void rememberTenant(jakarta.servlet.http.HttpServletResponse reply, String tenant) {
        // ok: vygl.java.cookie.cookieinsecure
        jakarta.servlet.http.Cookie tenantCookie = new jakarta.servlet.http.Cookie("tenant", tenant);
        tenantCookie.setSecure(true);
        tenantCookie.setPath("/");
        reply.addCookie(tenantCookie);
    }

    public javax.servlet.http.Cookie buildOnly(String value) {
        // ok: vygl.java.cookie.cookieinsecure
        javax.servlet.http.Cookie draft = new javax.servlet.http.Cookie("draft", value);
        return draft;
    }
}
