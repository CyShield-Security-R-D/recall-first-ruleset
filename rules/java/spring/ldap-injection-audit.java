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
}
