import java.io.IOException;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class InsecureCookieMissingFlags extends HttpServlet {

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String token = request.getParameter("token");

        // ruleid: vygl.java.servlet-jsp.insecure-cookie-missing-flags
        Cookie c = new Cookie("session", token);
        response.addCookie(c);
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String token = request.getParameter("token");

        // ok: vygl.java.servlet-jsp.insecure-cookie-missing-flags
        Cookie c = new Cookie("session", token);
        c.setHttpOnly(true);
        c.setSecure(true);
        response.addCookie(c);
    }
}
