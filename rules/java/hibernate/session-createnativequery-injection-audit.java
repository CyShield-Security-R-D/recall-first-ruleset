public class SessionCreatenativequeryInjectionAudit {
    public void bad(String taint) throws Exception {
        org.hibernate.Session s = null;
        // ruleid: vygl.java.hibernate.session-createnativequery-injection-audit
        s.createNativeQuery(taint);
    }

    public void good() throws Exception {
        org.hibernate.Session s = null;
        // ok: vygl.java.hibernate.session-createnativequery-injection-audit
        s.createNativeQuery("safe");
    }
}
