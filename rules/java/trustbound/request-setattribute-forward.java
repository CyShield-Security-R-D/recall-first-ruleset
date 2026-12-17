import java.io.IOException;
import javax.servlet.RequestDispatcher;
import javax.servlet.ServletException;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

// Trip search for a regional rail-ticket site. Request values are put into request scope
// and handed to JSP views that treat request attributes as trusted model data.
public class TripSearchServlet extends HttpServlet {

    enum SortOrder { DEPARTURE, DURATION, PRICE }

    private static final int RESULTS_PER_PAGE = 25;

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String destination = request.getParameter("to");
        // ruleid: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("destination", destination);

        int pageNumber = Integer.parseInt(request.getParameter("page"));
        // ok: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("pageNumber", pageNumber);

        SortOrder order = SortOrder.valueOf(request.getParameter("sort"));
        // ok: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("sortOrder", order);

        // ok: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("resultsPerPage", RESULTS_PER_PAGE);

        request.getRequestDispatcher("/WEB-INF/views/trips.jsp").forward(request, response);
    }

    void recentStationsPanel(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        Cookie[] cookies = request.getCookies();
        if (cookies != null) {
            for (Cookie crumb : cookies) {
                if ("lastStation".equals(crumb.getName())) {
                    // ruleid: vygl.java.trustbound.request-setattribute-forward
                    request.setAttribute("lastStation", crumb.getValue());
                }
            }
        }
        RequestDispatcher panel = request.getRequestDispatcher("/WEB-INF/fragments/recent.jsp");
        panel.include(request, response);
    }

    @GetMapping("/trips/region")
    public void regionPage(@RequestParam String region, HttpServletRequest request,
            HttpServletResponse response) throws ServletException, IOException {
        // ruleid: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("region", region);
        request.getRequestDispatcher("/WEB-INF/views/region.jsp").forward(request, response);
    }

    // The annotated-parameter source only matches a bare annotation; the usual form with a
    // name or attributes, @RequestParam("operator"), is not a source.
    @GetMapping("/trips/operator")
    public void operatorPage(@RequestParam("operator") String operator, HttpServletRequest request,
            HttpServletResponse response) throws ServletException, IOException {
        // todoruleid: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("operator", operator);
        request.getRequestDispatcher("/WEB-INF/views/operator.jsp").forward(request, response);
    }

    void rememberAndRedirect(HttpServletRequest request, HttpServletResponse response) throws IOException {
        String origin = request.getParameter("from");
        // No dispatch in this method: the attribute dies with the request.
        // ok: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("origin", origin);
        response.sendRedirect(request.getContextPath() + "/trips");
    }

    // "$ENUM.valueOf(...)" also matches String.valueOf, which passes the raw text through.
    void fareClassPage(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        // todoruleid: vygl.java.trustbound.request-setattribute-forward
        request.setAttribute("fareClass", String.valueOf(request.getParameter("class")));
        request.getRequestDispatcher("/WEB-INF/views/fares.jsp").forward(request, response);
    }
}
