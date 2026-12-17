import org.springframework.stereotype.Component;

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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        javax.xml.xpath.XPath x = null;
        // ok: vygl.java.spring.xpath-injection-audit
        x.compile(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        javax.xml.xpath.XPath x = null;
        // ruleid: vygl.java.spring.xpath-injection-audit
        x.compile(hidden);
    }
}
