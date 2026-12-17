public class LdapinjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.inject.ldapinjection-audit
        javax.naming.ldap.LdapName(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.inject.ldapinjection-audit
        javax.naming.ldap.LdapName("safe");
    }
}
