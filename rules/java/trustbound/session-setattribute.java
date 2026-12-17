import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.HttpSession;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.PathVariable;

public class SessionSetAttribute extends HttpServlet {

    protected void doGet(HttpServletRequest request, HttpServletResponse response) {
        String user = request.getParameter("user");
        String hdr = request.getHeader("X-User");
        Cookie[] cookies = request.getCookies();
        String token = cookies[0].getValue();
        HttpSession session = request.getSession();

        // ruleid: vygl.java.trustbound.session-setattribute
        session.setAttribute("user", user);
        // ruleid: vygl.java.trustbound.session-setattribute
        session.putValue("hdr", hdr);
        // ruleid: vygl.java.trustbound.session-setattribute
        session.setAttribute("token", token);
        // ruleid: vygl.java.trustbound.session-setattribute
        request.getSession().setAttribute("u2", request.getParameter("u2"));
        // ruleid: vygl.java.trustbound.session-setattribute
        request.getSession(true).setAttribute("u3", request.getParameter("u3"));
        // ruleid: vygl.java.trustbound.session-setattribute
        request.getSession().putValue("q", request.getQueryString());

        // ok: vygl.java.trustbound.session-setattribute
        session.setAttribute("count", Integer.parseInt(request.getParameter("count")));
        // ok: vygl.java.trustbound.session-setattribute
        session.setAttribute("role", "GUEST");
    }

    public void store(@RequestParam String name, @PathVariable String id,
                      HttpServletRequest request) {
        HttpSession session = request.getSession();
        // ruleid: vygl.java.trustbound.session-setattribute
        session.setAttribute("name", name);
        // ruleid: vygl.java.trustbound.session-setattribute
        session.setAttribute("id", id);
    }

    // Request-scope and application-scope attributes are not session state.
    public void requestScope(HttpServletRequest request, javax.servlet.ServletContext application) {
        String msg = request.getParameter("msg");
        // ok: vygl.java.trustbound.session-setattribute
        request.setAttribute("msg", msg);
        // ok: vygl.java.trustbound.session-setattribute
        application.setAttribute("lastMsg", msg);
    }

    // A session object whose declaration is not visible here is still recognised by its name.
    public void inheritedSession(HttpServletRequest request) {
        // ruleid: vygl.java.trustbound.session-setattribute
        this.userSession.setAttribute("msg", request.getParameter("msg"));
        // ... and so is a session obtained through a helper accessor.
        // ruleid: vygl.java.trustbound.session-setattribute
        SessionUtils.getSession(request).setAttribute("msg", request.getParameter("msg"));
    }

    // A session bound by its construction: neither a visible type nor a telling name.
    public void varSession(HttpServletRequest request) {
        var hs = request.getSession(false);
        // ruleid: vygl.java.trustbound.session-setattribute
        hs.setAttribute("role", request.getParameter("role"));
    }

    // Spring WebRequest: the scope argument decides whether this is a session write.
    public void scoped(HttpServletRequest request, org.springframework.web.context.request.WebRequest web) {
        // ruleid: vygl.java.trustbound.session-setattribute
        web.setAttribute("role", request.getParameter("role"), org.springframework.web.context.request.RequestAttributes.SCOPE_SESSION);
        // ok: vygl.java.trustbound.session-setattribute
        web.setAttribute("role", request.getParameter("role"), org.springframework.web.context.request.RequestAttributes.SCOPE_REQUEST);
    }
}
