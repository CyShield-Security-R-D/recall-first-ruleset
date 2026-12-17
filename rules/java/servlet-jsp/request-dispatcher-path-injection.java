import java.io.IOException;
import java.io.InputStream;
import java.net.URL;
import java.util.HashMap;
import java.util.Map;
import javax.servlet.RequestDispatcher;
import javax.servlet.ServletContext;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class RequestDispatcherPathInjection extends HttpServlet {

    private static final Map<String, String> VIEWS = new HashMap<>();
    static {
        VIEWS.put("profile", "/WEB-INF/views/profile.jsp");
        VIEWS.put("settings", "/WEB-INF/views/settings.jsp");
    }

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException, ServletException {
        String page = request.getParameter("page");
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        RequestDispatcher rd = request.getRequestDispatcher(page);
        rd.forward(request, response);

        String hdr = request.getHeader("X-View");
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        RequestDispatcher rd2 = getServletContext().getRequestDispatcher(hdr);
        rd2.include(request, response);
    }

    protected void doResource(HttpServletRequest request, HttpServletResponse response)
            throws IOException, ServletException {
        String res = request.getParameter("res");
        ServletContext ctx = getServletContext();
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        InputStream is = ctx.getResourceAsStream(res);
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        URL u = ctx.getResource(res);
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        String real = ctx.getRealPath(res);
        is.close();
    }

    protected void doClassLoader(HttpServletRequest request, HttpServletResponse response)
            throws IOException, ServletException {
        String res = request.getParameter("res");
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        InputStream is = getClass().getClassLoader().getResourceAsStream(res);
        // ruleid: vygl.java.servlet-jsp.request-dispatcher-path-injection
        InputStream is2 = getClass().getResourceAsStream(res);
        is.close();
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException, ServletException {
        String key = request.getParameter("view");
        String view = VIEWS.getOrDefault(key, "/WEB-INF/views/profile.jsp");
        // ok: vygl.java.servlet-jsp.request-dispatcher-path-injection
        RequestDispatcher rd = request.getRequestDispatcher(view);
        rd.forward(request, response);
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException, ServletException {
        // ok: vygl.java.servlet-jsp.request-dispatcher-path-injection
        RequestDispatcher rd = request.getRequestDispatcher("/WEB-INF/views/home.jsp");
        rd.forward(request, response);
    }
}
