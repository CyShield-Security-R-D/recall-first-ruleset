package spring;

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
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class XpathInjectionController {

    private Document doc;
    private Element dom4jRoot;

    @GetMapping("/find")
    public Object find(@RequestParam String user) throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // ruleid: vygl.java.spring.xpath-injection
        XPathExpression expr = xpath.compile("/users/user[@name='" + user + "']");
        return expr.evaluate(doc, XPathConstants.NODESET);
    }

    @GetMapping("/eval")
    public Object eval(@RequestParam String role) throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // ruleid: vygl.java.spring.xpath-injection
        return xpath.evaluate("//account[@role='" + role + "']", doc, XPathConstants.NODESET);
    }

    @GetMapping("/apache/{user}")
    public Object apache(@PathVariable String user) throws Exception {
        // ruleid: vygl.java.spring.xpath-injection
        NodeList nl = XPathAPI.selectNodeList(doc, "//user[@name='" + user + "']");
        // ruleid: vygl.java.spring.xpath-injection
        Node n = XPathAPI.selectSingleNode(doc, "//user[@id='" + user + "']");
        return nl;
    }

    @GetMapping("/dom4j")
    public Object dom4j(@RequestHeader String user) throws Exception {
        // ruleid: vygl.java.spring.xpath-injection
        org.dom4j.XPath xp = DocumentHelper.createXPath("//user[@name='" + user + "']");
        // ruleid: vygl.java.spring.xpath-injection
        java.util.List<?> r = dom4jRoot.selectNodes("//user[@name='" + user + "']");
        // ruleid: vygl.java.spring.xpath-injection
        org.dom4j.Node sn = dom4jRoot.selectSingleNode("//user[@id='" + user + "']");
        return r;
    }

    @GetMapping("/jdom")
    public Object jdom(@RequestParam String name) throws Exception {
        // ruleid: vygl.java.spring.xpath-injection
        org.jdom.xpath.XPath xp = org.jdom.xpath.XPath.newInstance("//user[@name='" + name + "']");
        return xp;
    }

    @GetMapping("/safe-fixed")
    public Object safeFixed() throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        // ok: vygl.java.spring.xpath-injection
        return xpath.evaluate("/users/user[@name='admin']", doc, XPathConstants.NODESET);
    }

    @GetMapping("/safe-binding")
    public Object safeBinding(@RequestParam String user) throws Exception {
        XPath xpath = XPathFactory.newInstance().newXPath();
        xpath.setXPathVariableResolver(v -> user);
        // ok: vygl.java.spring.xpath-injection
        return xpath.evaluate("/users/user[name=$uname]", doc, XPathConstants.NODESET);
    }

    // compile()/evaluate()/eval() on receivers that are not XPath objects.
    private javax.script.ScriptEngine rules;

    @GetMapping("/not-xpath")
    public Object notXpath(@RequestParam String q) throws Exception {
        // ok: vygl.java.spring.xpath-injection
        java.util.regex.Pattern re = java.util.regex.Pattern.compile(q);
        // ok: vygl.java.spring.xpath-injection
        boolean hit = re.matcher("abc").matches();
        // An XPath in a 'var' local has no visible type or telling name: bound by construction.
        var xq = javax.xml.xpath.XPathFactory.newInstance().newXPath();
        // ruleid: vygl.java.spring.xpath-injection
        xq.compile("//user[name='" + q + "']");
        // ok: vygl.java.spring.xpath-injection
        return rules.eval(q);
    }
}
