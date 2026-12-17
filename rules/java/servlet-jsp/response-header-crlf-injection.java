import java.io.IOException;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class ResponseHeaderCrlfInjection extends HttpServlet {

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String lang = request.getParameter("lang");

        // ruleid: vygl.java.servlet-jsp.response-header-crlf-injection
        response.setHeader("Content-Language", lang);
        response.getWriter().write("ok");
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String lang = request.getParameter("lang");
        String safe = lang.replaceAll("[\r\n]", "");

        // ok: vygl.java.servlet-jsp.response-header-crlf-injection
        response.setHeader("Content-Language", safe);
        response.getWriter().write("ok");
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        // ok: vygl.java.servlet-jsp.response-header-crlf-injection
        response.setHeader("Content-Language", "en-US");
        response.getWriter().write("ok");
    }
}
