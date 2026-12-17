public class SessionCreatesqlqueryInjectionAudit {
    public void bad(String taint) throws Exception {
        org.hibernate.Session s = null;
        // ruleid: vygl.java.hibernate.session-createsqlquery-injection-audit
        s.createSQLQuery(taint);
    }

    public void good() throws Exception {
        org.hibernate.Session s = null;
        // ok: vygl.java.hibernate.session-createsqlquery-injection-audit
        s.createSQLQuery("safe");
    }
}
