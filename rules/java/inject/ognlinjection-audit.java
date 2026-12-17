public class OgnlinjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.inject.ognlinjection-audit
        com.opensymphony.xwork2.util.TextParseUtil.shallBeIncluded(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.inject.ognlinjection-audit
        com.opensymphony.xwork2.util.TextParseUtil.shallBeIncluded("safe");
    }
}
