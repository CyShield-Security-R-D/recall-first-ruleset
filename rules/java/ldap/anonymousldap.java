package fixtures.directory;

import javax.naming.Context;

public class StaffDirectoryConnector {

    private static final String DIRECTORY_URL = "ldaps://staff-directory.internal:636";

    private javax.naming.directory.DirContext connect(java.util.Hashtable<?, ?> jndiEnv) throws Exception {
        return new javax.naming.directory.InitialDirContext(jndiEnv);
    }

    // Binds without any credentials at all.
    public javax.naming.directory.DirContext openGuestSession() throws Exception {
        java.util.Hashtable<String, String> settings = new java.util.Hashtable<>();
        settings.put(Context.INITIAL_CONTEXT_FACTORY, "com.sun.jndi.ldap.LdapCtxFactory");
        settings.put(Context.PROVIDER_URL, DIRECTORY_URL);
        // ruleid: vygl.java.ldap.anonymousldap
        settings.put(Context.SECURITY_AUTHENTICATION, "none");
        return connect(settings);
    }

    // The same mistake made through a Properties object.
    public javax.naming.directory.DirContext openLookupSession() throws Exception {
        java.util.Properties jndiProps = new java.util.Properties();
        jndiProps.put(Context.PROVIDER_URL, DIRECTORY_URL);
        // ruleid: vygl.java.ldap.anonymousldap
        jndiProps.put(Context.SECURITY_AUTHENTICATION, "none");
        return connect(jndiProps);
    }

    // Authenticated bind with a service account.
    public javax.naming.directory.DirContext openServiceSession(String bindDn, String bindSecret) throws Exception {
        java.util.Hashtable<String, String> settings = new java.util.Hashtable<>();
        settings.put(Context.PROVIDER_URL, DIRECTORY_URL);
        // ok: vygl.java.ldap.anonymousldap
        settings.put(Context.SECURITY_AUTHENTICATION, "simple");
        settings.put(Context.SECURITY_PRINCIPAL, bindDn);
        settings.put(Context.SECURITY_CREDENTIALS, bindSecret);
        return connect(settings);
    }

    // SASL mechanism, credentials are negotiated by the JVM.
    public javax.naming.directory.DirContext openKerberosSession() throws Exception {
        java.util.Hashtable<String, String> settings = new java.util.Hashtable<>();
        settings.put(Context.PROVIDER_URL, DIRECTORY_URL);
        // ok: vygl.java.ldap.anonymousldap
        settings.put(Context.SECURITY_AUTHENTICATION, "GSSAPI");
        // ok: vygl.java.ldap.anonymousldap
        settings.put(Context.REFERRAL, "none");
        return connect(settings);
    }
}
