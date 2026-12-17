package jaxrs;

import javax.xml.xpath.XPath;
import javax.xml.xpath.XPathConstants;
import javax.xml.xpath.XPathExpression;
import javax.xml.xpath.XPathFactory;
import org.w3c.dom.Document;
import org.w3c.dom.Node;
import org.w3c.dom.NodeList;
import org.apache.xpath.XPathAPI;
import org.dom4j.DocumentHelper;
import org.dom4j.Element;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.HeaderParam;
import javax.ws.rs.CookieParam;

@Path("/xpath")
public class XpathInjection {

    private Document doc;
    private Element dom4jRoot;

    @GET
    @Path("/find")
    public Object find(@QueryParam("user") String user) throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // ruleid: vygl.java.jax-rs.xpath-injection
        XPathExpression expr = xpath.compile("/users/user[@name='" + user + "']");
        return expr.evaluate(doc, XPathConstants.NODESET);
    }

    @GET
    @Path("/eval")
    public Object eval(@QueryParam("role") String role) throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // ruleid: vygl.java.jax-rs.xpath-injection
        return xpath.evaluate("//account[@role='" + role + "']", doc, XPathConstants.NODESET);
    }

    @GET
    @Path("/apache")
    public Object apache(@HeaderParam("X-User") String user) throws Exception {
        // ruleid: vygl.java.jax-rs.xpath-injection
        NodeList nl = XPathAPI.selectNodeList(doc, "//user[@name='" + user + "']");
        // ruleid: vygl.java.jax-rs.xpath-injection
        Node n = XPathAPI.selectSingleNode(doc, "//user[@id='" + user + "']");
        return nl;
    }

    @GET
    @Path("/dom4j")
    public Object dom4j(@CookieParam("u") String user) throws Exception {
        // ruleid: vygl.java.jax-rs.xpath-injection
        org.dom4j.XPath xp = DocumentHelper.createXPath("//user[@name='" + user + "']");
        // ruleid: vygl.java.jax-rs.xpath-injection
        java.util.List<?> r = dom4jRoot.selectNodes("//user[@name='" + user + "']");
        // ruleid: vygl.java.jax-rs.xpath-injection
        org.dom4j.Node sn = dom4jRoot.selectSingleNode("//user[@id='" + user + "']");
        return r;
    }

    @GET
    @Path("/jdom")
    public Object jdom(@QueryParam("name") String name) throws Exception {
        // ruleid: vygl.java.jax-rs.xpath-injection
        org.jdom.xpath.XPath xp = org.jdom.xpath.XPath.newInstance("//user[@name='" + name + "']");
        return xp;
    }

    @GET
    @Path("/safe-fixed")
    public Object safeFixed() throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // ok: vygl.java.jax-rs.xpath-injection
        return xpath.evaluate("/users/user[@name='admin']", doc, XPathConstants.NODESET);
    }

    @GET
    @Path("/safe-allowlist")
    public Object safeAllowlist(@QueryParam("field") String field) throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        String expr;
        switch (field) {
            case "name":
                expr = "/users/user/name";
                break;
            default:
                expr = "/users/user/id";
        }
        // ok: vygl.java.jax-rs.xpath-injection
        return xpath.evaluate(expr, doc, XPathConstants.NODESET);
    }
}
