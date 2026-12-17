import org.hibernate.Session;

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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        org.hibernate.Session s = null;
        // ok: vygl.java.hibernate.session-createsqlquery-injection-audit
        s.createSQLQuery(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        org.hibernate.Session s = null;
        // ruleid: vygl.java.hibernate.session-createsqlquery-injection-audit
        s.createSQLQuery(hidden);
    }
}
