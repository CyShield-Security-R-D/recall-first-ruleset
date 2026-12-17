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
}
