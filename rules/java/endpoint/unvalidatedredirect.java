import java.io.IOException;
import java.util.Set;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

// Sign-in flow of a hotel booking portal. After authentication the guest is sent on to the
// page they came from, which the browser passes back in a parameter or header.
public class GuestSignInServlet extends HttpServlet {

    private static final Set<String> LANDING_PAGES = Set.of("/stays", "/stays/upcoming", "/profile");

    @Override
    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String continueTo = request.getParameter("continue");
        // ruleid: vygl.java.endpoint.unvalidatedredirect
        response.sendRedirect(continueTo);
    }

    void backToReferrer(HttpServletRequest request, HttpServletResponse response) {
        String previousPage = request.getHeader("Referer");
        response.setStatus(HttpServletResponse.SC_SEE_OTHER);
        // ruleid: vygl.java.endpoint.unvalidatedredirect
        response.addHeader("Location", previousPage);
    }

    void toHelpArticle(HttpServletRequest request, HttpServletResponse response) throws IOException {
        String article = request.getQueryString();
        StringBuilder helpUrl = new StringBuilder("https://help.example.test/articles?");
        helpUrl.append(article);
        // ruleid: vygl.java.endpoint.unvalidatedredirect
        response.sendRedirect(helpUrl.toString());
    }

    void allowListed(HttpServletRequest request, HttpServletResponse response) throws IOException {
        String landing = request.getParameter("landing");
        if (LANDING_PAGES.contains(landing)) {
            // ok: vygl.java.endpoint.unvalidatedredirect
            response.sendRedirect(landing);
        } else {
            // ok: vygl.java.endpoint.unvalidatedredirect
            response.sendRedirect("/stays");
        }
    }

    void fixedDestination(HttpServletRequest request, HttpServletResponse response) throws IOException {
        String guestName = request.getParameter("guest");
        log("signed in: " + guestName);
        // ok: vygl.java.endpoint.unvalidatedredirect
        response.addHeader("Location", "/stays/upcoming");
    }

    // The source pattern only fires on an assignment, so a parameter used inline is missed.
    void inlineParameter(HttpServletRequest request, HttpServletResponse response) throws IOException {
        // todoruleid: vygl.java.endpoint.unvalidatedredirect
        response.sendRedirect(request.getParameter("returnTo"));
    }

    // getContextPath() is the deployed application's own prefix, not a free-form value, yet it
    // is listed as a source, so an ordinary in-app redirect is reported.
    void homeWithinApp(HttpServletRequest request, HttpServletResponse response) throws IOException {
        String appRoot = request.getContextPath();
        // todook: vygl.java.endpoint.unvalidatedredirect
        response.sendRedirect(appRoot + "/stays");
    }
}
