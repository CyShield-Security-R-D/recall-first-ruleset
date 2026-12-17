package jacksonxml;

import com.fasterxml.jackson.dataformat.xml.XmlMapper;
import javax.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;

public class XmlMapperUntrustedReadvalue {

    private final XmlMapper mapper = new XmlMapper();

    public Object handle(HttpServletRequest request) throws Exception {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Object.class);
    }

    public Order handleTyped(HttpServletRequest request) throws Exception {
        String body = request.getParameter("payload");
        // ruleid: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Order.class);
    }

    public Object handleHeader(HttpServletRequest request) throws Exception {
        String body = request.getHeader("X-Payload");
        // ruleid: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Object.class);
    }

    public Object handleCookie(HttpServletRequest request) throws Exception {
        String body = request.getCookies()[0].getValue();
        // ruleid: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Object.class);
    }

    public Object handleRequestBody(@RequestBody String body) throws Exception {
        // ruleid: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Object.class);
    }

    public Object handleRequestHeader(@RequestHeader("X-Payload") String body) throws Exception {
        // ruleid: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Order.class);
    }

    public Order handleConstant() throws Exception {
        // ok: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue("<order><id>1</id></order>", Order.class);
    }

    static class Order {
        public int id;
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Object handleRequestBodyUnannotatedHelper(String body) throws Exception {
        // ok: vygl.java.jackson-xml.xmlmapper-untrusted-readvalue
        return mapper.readValue(body, Object.class);
    }
}
