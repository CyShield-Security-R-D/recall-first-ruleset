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
}
