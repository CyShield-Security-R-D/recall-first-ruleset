import java.io.IOException;
import java.util.HashMap;
import java.util.Map;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class OpenRedirectSendRedirect extends HttpServlet {

    private static final Map<String, String> ALLOWED = new HashMap<>();
    static {
        ALLOWED.put("home", "/home");
        ALLOWED.put("help", "/help");
    }

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String next = request.getParameter("next");

        // ruleid: vygl.java.servlet-jsp.open-redirect-sendredirect
        response.sendRedirect(next);
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String key = request.getParameter("dest");
        String target = ALLOWED.getOrDefault(key, "/home");

        // ok: vygl.java.servlet-jsp.open-redirect-sendredirect
        response.sendRedirect(target);
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        // ok: vygl.java.servlet-jsp.open-redirect-sendredirect
        response.sendRedirect("/dashboard");
    }
}
