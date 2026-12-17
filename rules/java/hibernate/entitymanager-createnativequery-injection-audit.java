import org.hibernate.Session;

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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        javax.persistence.EntityManager e = null;
        // ok: vygl.java.hibernate.entitymanager-createnativequery-injection-audit
        e.createNativeQuery(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        javax.persistence.EntityManager e = null;
        // ruleid: vygl.java.hibernate.entitymanager-createnativequery-injection-audit
        e.createNativeQuery(hidden);
    }
}
