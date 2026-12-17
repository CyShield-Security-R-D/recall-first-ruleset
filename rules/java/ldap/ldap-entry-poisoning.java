package fixtures.directory;

import javax.naming.directory.SearchControls;

public class PrinterLookup {

    private final javax.naming.directory.DirContext directory;

    public PrinterLookup(javax.naming.directory.DirContext directory) {
        this.directory = directory;
    }

    // Asking the server to hand back deserialised Java objects.
    public javax.naming.NamingEnumeration<?> byFloor(String floorFilter) throws Exception {
        SearchControls scope = new SearchControls();
        scope.setSearchScope(SearchControls.ONELEVEL_SCOPE);
        // ruleid: vygl.java.ldap.ldap-entry-poisoning
        scope.setReturningObjFlag(true);
        return directory.search("ou=printers,dc=corp,dc=test", floorFilter, scope);
    }

    // Same flag switched on through the six-argument constructor.
    public javax.naming.NamingEnumeration<?> everywhere(String anyFilter) throws Exception {
        String[] wanted = {"cn", "printerLocation"};
        // ruleid: vygl.java.ldap.ldap-entry-poisoning
        SearchControls deep = new SearchControls(SearchControls.SUBTREE_SCOPE, 50L, 3000, wanted, true, false);
        return directory.search("dc=corp,dc=test", anyFilter, deep);
    }

    // Attributes only, nothing gets reconstructed from the entry.
    public javax.naming.NamingEnumeration<?> namesOnly(String anyFilter) throws Exception {
        String[] wanted = {"cn"};
        // ok: vygl.java.ldap.ldap-entry-poisoning
        SearchControls flat = new SearchControls(SearchControls.SUBTREE_SCOPE, 50L, 3000, wanted, false, false);
        return directory.search("dc=corp,dc=test", anyFilter, flat);
    }

    // Flag explicitly turned off.
    public javax.naming.NamingEnumeration<?> singleEntry(String entryDn) throws Exception {
        SearchControls exact = new SearchControls();
        exact.setSearchScope(SearchControls.OBJECT_SCOPE);
        // ok: vygl.java.ldap.ldap-entry-poisoning
        exact.setReturningObjFlag(false);
        return directory.search(entryDn, "(objectClass=*)", exact);
    }
}
