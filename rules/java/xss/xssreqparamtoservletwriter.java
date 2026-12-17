package fixtures.catalogue;

import java.io.PrintWriter;
import javax.servlet.http.HttpServletRequest;

public class ProductSearchServlet extends javax.servlet.http.HttpServlet {

    @Override
    protected void doGet(HttpServletRequest query, javax.servlet.http.HttpServletResponse page) throws java.io.IOException {
        page.setContentType("text/html;charset=UTF-8");
        String keyword = query.getParameter("keyword");
        PrintWriter html = page.getWriter();

        // Search term reflected into the page unencoded.
        // ruleid: vygl.java.xss.xssreqparamtoservletwriter
        html.println("<h1>Results for " + keyword + "</h1>");

        String sortColumn = query.getHeader("X-Sort-Column");
        // ruleid: vygl.java.xss.xssreqparamtoservletwriter
        page.getWriter().write("<span class='sort'>" + sortColumn + "</span>");

        // Encoded for the HTML context before it is written.
        String safeKeyword = org.owasp.encoder.Encode.forHtml(keyword);
        // ok: vygl.java.xss.xssreqparamtoservletwriter
        html.println("<p>You searched for " + safeKeyword + "</p>");

        // Static markup.
        // ok: vygl.java.xss.xssreqparamtoservletwriter
        html.println("<footer>Catalogue search</footer>");
    }

    // String arguments of helper methods are treated as untrusted too.
    void renderEmptyState(String suggestion, PrintWriter html) {
        // ruleid: vygl.java.xss.xssreqparamtoservletwriter
        html.print("<em>Did you mean " + suggestion + "?</em>");
    }

    // A number cannot carry markup.
    void renderHitCount(int hits, PrintWriter html) {
        // ok: vygl.java.xss.xssreqparamtoservletwriter
        html.print("<strong>" + hits + " hits</strong>");
    }
}
