package jacksonxml;

import java.io.ByteArrayInputStream;
import java.io.ObjectInputStream;
import java.net.Socket;
import javax.servlet.http.HttpServletRequest;

public class ObjectInputStreamReadobject {

    public Object handle(HttpServletRequest request) throws Exception {
        // ruleid: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(request.getInputStream());
        return ois.readObject();
    }

    public Object handleParam(HttpServletRequest request) throws Exception {
        byte[] raw = request.getParameter("blob").getBytes();
        // ruleid: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        return ois.readObject();
    }

    public Object handleHeader(HttpServletRequest request) throws Exception {
        byte[] raw = request.getHeader("X-Blob").getBytes();
        // ruleid: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        return ois.readObject();
    }

    public Object handleCookie(HttpServletRequest request) throws Exception {
        byte[] raw = request.getCookies()[0].getValue().getBytes();
        // ruleid: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(raw));
        return ois.readObject();
    }

    public Object handlePart(HttpServletRequest request) throws Exception {
        // ruleid: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(request.getPart("file").getInputStream());
        return ois.readObject();
    }

    public Object handleSocket(Socket socket) throws Exception {
        // ruleid: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(socket.getInputStream());
        return ois.readUnshared();
    }

    public Object handleTrusted(byte[] trustedBytes) throws Exception {
        // ok: vygl.java.jackson-xml.object-input-stream-readobject
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(trustedBytes));
        return ois.readObject();
    }
}
