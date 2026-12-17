public class EntitymanagerCreatenativequeryInjectionAudit {
    public void bad(String taint) throws Exception {
        javax.persistence.EntityManager e = null;
        // ruleid: vygl.java.hibernate.entitymanager-createnativequery-injection-audit
        e.createNativeQuery(taint);
    }

    public void good() throws Exception {
        javax.persistence.EntityManager e = null;
        // ok: vygl.java.hibernate.entitymanager-createnativequery-injection-audit
        e.createNativeQuery("safe");
    }
}
