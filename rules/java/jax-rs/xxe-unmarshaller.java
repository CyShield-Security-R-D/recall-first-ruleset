package jaxrs;

import java.io.InputStream;
import java.io.StringReader;
import javax.xml.bind.JAXBContext;
import javax.xml.bind.Unmarshaller;
import javax.ws.rs.Consumes;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.FormParam;

@Path("/xml")
public class XxeUnmarshaller {

    @POST
    @Path("/import")
    @Consumes("application/xml")
    public Object importXml(InputStream body) throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller u = ctx.createUnmarshaller();
        // ruleid: vygl.java.jax-rs.xxe-unmarshaller
        return u.unmarshal(body);
    }

    @POST
    @Path("/import-form")
    public Object importForm(@FormParam("xml") String xml) throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller u = ctx.createUnmarshaller();
        // ruleid: vygl.java.jax-rs.xxe-unmarshaller
        return u.unmarshal(new StringReader(xml));
    }

    @POST
    @Path("/safe-static")
    public Object safeStatic() throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller u = ctx.createUnmarshaller();
        // ok: vygl.java.jax-rs.xxe-unmarshaller
        return u.unmarshal(new StringReader("<order id=\"1\"/>"));
    }

    public static class Order {
        public String id;
    }

    // A stream that is not the entity parameter of a resource method (here: a helper reading a
    // configuration file) is not request data.
    private Object loadBundledConfig(InputStream config) throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller u = ctx.createUnmarshaller();
        // ok: vygl.java.jax-rs.xxe-unmarshaller
        return u.unmarshal(config);
    }

    @javax.ws.rs.PUT
    @Path("/replace")
    public Object replaceXml(java.io.Reader body) throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller u = ctx.createUnmarshaller();
        // ruleid: vygl.java.jax-rs.xxe-unmarshaller
        return u.unmarshal(body);
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Object importFormUnannotatedHelper(String xml) throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller u = ctx.createUnmarshaller();
        // ok: vygl.java.jax-rs.xxe-unmarshaller
        return u.unmarshal(new StringReader(xml));
    }
}
