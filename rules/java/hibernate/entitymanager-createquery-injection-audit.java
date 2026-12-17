public class EntitymanagerCreatequeryInjectionAudit {
    public void bad(String taint) throws Exception {
        javax.persistence.EntityManager e = null;
        // ruleid: vygl.java.hibernate.entitymanager-createquery-injection-audit
        e.createQuery(taint);
    }

    public void good() throws Exception {
        javax.persistence.EntityManager e = null;
        // ok: vygl.java.hibernate.entitymanager-createquery-injection-audit
        e.createQuery("safe");
    }
}
