import javax.servlet.ServletContext;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.jsp.PageContext;
import javax.portlet.PortletSession;
import org.springframework.web.context.request.RequestAttributes;

public class ApplicationScopeSetAttribute extends HttpServlet {

    protected void doGet(HttpServletRequest request, HttpServletResponse response) {
        String user = request.getParameter("user");
        String hdr = request.getHeader("X-User");
        ServletContext app = request.getServletContext();

        // ruleid: vygl.java.trustbound.application-scope-setattribute
        app.setAttribute("user", user);
        // ruleid: vygl.java.trustbound.application-scope-setattribute
        getServletContext().setAttribute("hdr", hdr);
        // ruleid: vygl.java.trustbound.application-scope-setattribute
        request.getServletContext().setAttribute("q", request.getQueryString());

        // ok: vygl.java.trustbound.application-scope-setattribute
        app.setAttribute("count", Integer.parseInt(request.getParameter("count")));
        // ok: vygl.java.trustbound.application-scope-setattribute
        app.setAttribute("mode", "PROD");
    }

    void jsp(PageContext pc, HttpServletRequest request) {
        String v = request.getParameter("v");
        // ruleid: vygl.java.trustbound.application-scope-setattribute
        pc.setAttribute("v", v, PageContext.SESSION_SCOPE);
        // ruleid: vygl.java.trustbound.application-scope-setattribute
        pc.setAttribute("w", request.getParameter("w"), PageContext.APPLICATION_SCOPE);
    }

    void spring(RequestAttributes ra, HttpServletRequest request) {
        // ruleid: vygl.java.trustbound.application-scope-setattribute
        ra.setAttribute("h", request.getHeader("X-Tok"), RequestAttributes.SCOPE_SESSION);
    }

    void portlet(PortletSession ps, HttpServletRequest request) {
        // ruleid: vygl.java.trustbound.application-scope-setattribute
        ps.setAttribute("p", request.getParameter("p"));
    }
}
