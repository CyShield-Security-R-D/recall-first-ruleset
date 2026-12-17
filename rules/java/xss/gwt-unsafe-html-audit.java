public class GwtUnsafeHtmlAudit {
    public void bad(String taint) throws Exception {
        com.google.gwt.dom.client.Element e = null;
        // ruleid: vygl.java.xss.gwt-unsafe-html-audit
        e.setInnerHTML(taint);
    }

    public void good() throws Exception {
        com.google.gwt.dom.client.Element e = null;
        // ok: vygl.java.xss.gwt-unsafe-html-audit
        e.setInnerHTML("safe");
    }
}
