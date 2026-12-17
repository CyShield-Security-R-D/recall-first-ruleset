import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.ObjectInputStream;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;

public class DeserializationObjectInputStream extends HttpServlet {

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        try {
            // ruleid: vygl.java.servlet-jsp.deserialization-objectinputstream
            ObjectInputStream ois = new ObjectInputStream(request.getInputStream());
            Object obj = ois.readObject();
            response.getWriter().write(String.valueOf(obj));
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    protected void fromReader(HttpServletRequest request) throws Exception {
        byte[] raw = request.getReader().readLine().getBytes();
        // ruleid: vygl.java.servlet-jsp.deserialization-objectinputstream
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        ois.readObject();
    }

    protected void fromParam(HttpServletRequest request) throws Exception {
        byte[] raw = request.getParameter("blob").getBytes();
        // ruleid: vygl.java.servlet-jsp.deserialization-objectinputstream
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        ois.readObject();
    }

    protected void fromHeader(HttpServletRequest request) throws Exception {
        byte[] raw = request.getHeader("X-Blob").getBytes();
        // ruleid: vygl.java.servlet-jsp.deserialization-objectinputstream
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        ois.readUnshared();
    }

    protected void fromCookie(HttpServletRequest request) throws Exception {
        byte[] raw = request.getCookies()[0].getValue().getBytes();
        // ruleid: vygl.java.servlet-jsp.deserialization-objectinputstream
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        ois.readObject();
    }

    protected void fromPart(HttpServletRequest request) throws Exception {
        // ruleid: vygl.java.servlet-jsp.deserialization-objectinputstream
        ObjectInputStream ois = new ObjectInputStream(request.getPart("file").getInputStream());
        ois.readObject();
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        // JSON parsing of the body is not native deserialization
        // ok: vygl.java.servlet-jsp.deserialization-objectinputstream
        String body = new String(request.getInputStream().readAllBytes());
        response.getWriter().write(body);
    }
}
