package jdbc;

import java.io.PrintWriter;
import java.sql.ResultSet;
import javax.servlet.http.HttpServletResponse;
import org.owasp.encoder.Encode;

public class resultset_to_response_xss {

    public void show(ResultSet rs, HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        String bio = rs.getString("bio");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.println("<div>" + bio + "</div>");
    }

    public void showWrite(ResultSet rs, HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        String name = rs.getString(1);
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.write(name);
    }

    public void showObj(ResultSet rs, HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        Object v = rs.getObject("note");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.print(v);
    }

    public void overloads(ResultSet rs, HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        String bio = rs.getString("bio");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.append("<i>" + bio + "</i>");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.printf("<b>%s</b>", bio);
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.format("<u>%s</u>", bio);
    }

    public void nstringSource(ResultSet rs, HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        String bio = rs.getNString("bio");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        out.println("<div>" + bio + "</div>");
    }

    public void writerViaResponse(ResultSet rs, HttpServletResponse resp) throws Exception {
        String bio = rs.getString("bio");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        resp.getWriter().write("<div>" + bio + "</div>");
    }

    public void outputStream(ResultSet rs, HttpServletResponse resp) throws Exception {
        String bio = rs.getString("bio");
        // ruleid: vygl.java.jdbc.resultset-to-response-xss
        resp.getOutputStream().print("<div>" + bio + "</div>");
    }

    public void safeEncoded(ResultSet rs, HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        String bio = rs.getString("bio");
        // ok: vygl.java.jdbc.resultset-to-response-xss
        out.println("<div>" + Encode.forHtml(bio) + "</div>");
    }

    public void safeConstant(HttpServletResponse resp) throws Exception {
        PrintWriter out = resp.getWriter();
        // ok: vygl.java.jdbc.resultset-to-response-xss
        out.println("<div>static content</div>");
    }
}
