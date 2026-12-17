public class XpathInjectionAudit {
    public void bad(String taint) throws Exception {
        javax.xml.xpath.XPath x = null;
        // ruleid: vygl.java.spring.xpath-injection-audit
        x.compile(taint);
    }

    public void good() throws Exception {
        javax.xml.xpath.XPath x = null;
        // ok: vygl.java.spring.xpath-injection-audit
        x.compile("safe");
    }
}
