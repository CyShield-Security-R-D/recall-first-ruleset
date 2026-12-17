import java.io.IOException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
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

public class XPathInjectionGetParameter extends HttpServlet {

    private Document doc;
    private Element dom4jRoot;
    private org.jdom2.xpath.XPathFactory jdomFactory;

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String user = request.getParameter("user");
        String role = request.getHeader("X-Role");
        XPath xpath = XPathFactory.newInstance().newXPath();

        try {
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            XPathExpression e1 = xpath.compile("/users/user[name='" + user + "']");
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            NodeList n2 = (NodeList) xpath.evaluate(
                    "/users/user[name='" + user + "']", doc, XPathConstants.NODESET);
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            NodeList n3 = XPathAPI.selectNodeList(doc, "//account[@role='" + role + "']");
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            Node n4 = XPathAPI.selectSingleNode(doc, "//account[@id='" + user + "']");
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            org.dom4j.XPath xp5 = DocumentHelper.createXPath("//user[@name='" + user + "']");
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            java.util.List<?> n6 = dom4jRoot.selectNodes("//user[@name='" + user + "']");
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            org.dom4j.Node n7 = dom4jRoot.selectSingleNode("//user[@id='" + user + "']");
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            org.jdom2.xpath.XPathExpression<?> n8 = jdomFactory.compile("//user[@name='" + user + "']");
            response.getWriter().write("ok");
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // variable binding keeps the expression constant
        xpath.setXPathVariableResolver(v -> request.getParameter("user"));
        try {
            // ok: vygl.java.servlet-jsp.xpath-injection-getparameter
            NodeList nodes = (NodeList) xpath.evaluate(
                    "/users/user[name=$uname]", doc, XPathConstants.NODESET);
            // ok: vygl.java.servlet-jsp.xpath-injection-getparameter
            XPathExpression e2 = xpath.compile("/users/user[name=$uname]");
            response.getWriter().write("count=" + nodes.getLength());
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    // compile()/eval() on receivers that are not XPath objects.
    private javax.script.ScriptEngine rules;

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String q = request.getParameter("q");
        try {
            // ok: vygl.java.servlet-jsp.xpath-injection-getparameter
            java.util.regex.Pattern re = java.util.regex.Pattern.compile(q);
            // ok: vygl.java.servlet-jsp.xpath-injection-getparameter
            Object r = rules.eval(q);
            // An XPath in a 'var' local has no visible type or telling name: bound by construction.
            var xq = javax.xml.xpath.XPathFactory.newInstance().newXPath();
            // ruleid: vygl.java.servlet-jsp.xpath-injection-getparameter
            xq.compile("//user[name='" + q + "']");
        } catch (Exception e) {
            response.sendError(500);
        }
    }
}
