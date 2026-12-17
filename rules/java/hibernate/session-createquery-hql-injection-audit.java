public class SessionCreatequeryHqlInjectionAudit {
    public void bad(String taint) throws Exception {
        org.hibernate.Session s = null;
        // ruleid: vygl.java.hibernate.session-createquery-hql-injection-audit
        s.createQuery(taint);
    }

    public void good() throws Exception {
        org.hibernate.Session s = null;
        // ok: vygl.java.hibernate.session-createquery-hql-injection-audit
        s.createQuery("safe");
    }
}
