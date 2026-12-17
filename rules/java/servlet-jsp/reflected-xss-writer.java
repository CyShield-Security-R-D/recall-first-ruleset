import java.io.IOException;
import java.io.PrintWriter;
import javax.servlet.ServletOutputStream;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.owasp.encoder.Encode;

public class ReflectedXssWriter extends HttpServlet {

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("name");
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();

        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        out.println("<h1>Hello " + name + "</h1>");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        out.print("<p>" + name + "</p>");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        out.write("<span>" + name + "</span>");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        out.append("<i>" + name + "</i>");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        out.printf("<b>%s</b>", name);
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        out.format("<u>%s</u>", name);
    }

    protected void headerSink(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String ua = request.getHeader("User-Agent");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        response.getWriter().write("<div>" + ua + "</div>");
    }

    protected void queryStringSink(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String q = request.getQueryString();
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        response.getWriter().println(q);
    }

    protected void uriSink(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String uri = request.getRequestURI();
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        response.getWriter().print("<a>" + uri + "</a>");
    }

    protected void cookieSink(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        Cookie[] cookies = request.getCookies();
        String v = cookies[0].getValue();
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        response.getWriter().write("<p>" + v + "</p>");
    }

    protected void outputStreamSink(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("name");
        ServletOutputStream os = response.getOutputStream();
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        os.print("<h1>" + name + "</h1>");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        os.write(("<h1>" + name + "</h1>").getBytes());
    }

    protected void sendErrorSink(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("name");
        // ruleid: vygl.java.servlet-jsp.reflected-xss-writer
        response.sendError(400, "Bad value: " + name);
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("name");
        response.setContentType("text/html");
        PrintWriter out = response.getWriter();

        // ok: vygl.java.servlet-jsp.reflected-xss-writer
        out.println("<h1>Hello " + Encode.forHtml(name) + "</h1>");
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        PrintWriter out = response.getWriter();
        // ok: vygl.java.servlet-jsp.reflected-xss-writer
        out.println("<h1>Static greeting</h1>");
    }
}
