import org.springframework.stereotype.Component;

public class LdapInjectionAudit {
    public void bad(String taint) throws Exception {
        javax.naming.directory.DirContext d = null;
        // ruleid: vygl.java.spring.ldap-injection-audit
        d.search(taint);
    }

    public void good() throws Exception {
        javax.naming.directory.DirContext d = null;
        // ok: vygl.java.spring.ldap-injection-audit
        d.search("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        javax.naming.directory.DirContext d = null;
        // ok: vygl.java.spring.ldap-injection-audit
        d.search(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        javax.naming.directory.DirContext d = null;
        // ruleid: vygl.java.spring.ldap-injection-audit
        d.search(hidden);
    }
}
