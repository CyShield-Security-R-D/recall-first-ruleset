public class LdapSdkInjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.ldap.ldap-sdk-injection-audit
        com.unboundid.ldap.sdk.Filter.create(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.ldap.ldap-sdk-injection-audit
        com.unboundid.ldap.sdk.Filter.create("safe");
    }
}
