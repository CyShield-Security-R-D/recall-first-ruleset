import org.hibernate.Session;

public class StatelesssessionCreatequeryInjectionAudit {
    public void bad(String taint) throws Exception {
        org.hibernate.StatelessSession s = null;
        // ruleid: vygl.java.hibernate.statelesssession-createquery-injection-audit
        s.createQuery(taint);
    }

    public void good() throws Exception {
        org.hibernate.StatelessSession s = null;
        // ok: vygl.java.hibernate.statelesssession-createquery-injection-audit
        s.createQuery("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        org.hibernate.StatelessSession s = null;
        // ok: vygl.java.hibernate.statelesssession-createquery-injection-audit
        s.createQuery(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        org.hibernate.StatelessSession s = null;
        // ruleid: vygl.java.hibernate.statelesssession-createquery-injection-audit
        s.createQuery(hidden);
    }
}
