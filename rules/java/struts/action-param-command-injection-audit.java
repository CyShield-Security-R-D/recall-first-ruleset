public class ActionParamCommandInjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.struts.action-param-command-injection-audit
        rt.exec(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.struts.action-param-command-injection-audit
        rt.exec("safe");
    }
}
