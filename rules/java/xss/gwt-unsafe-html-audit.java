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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        com.google.gwt.dom.client.Element e = null;
        // ok: vygl.java.xss.gwt-unsafe-html-audit
        e.setInnerHTML(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        com.google.gwt.dom.client.Element e = null;
        // ruleid: vygl.java.xss.gwt-unsafe-html-audit
        e.setInnerHTML(hidden);
    }
}
