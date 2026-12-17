package staff.directory;

import javax.naming.NamingEnumeration;
import javax.naming.directory.*;
import org.springframework.ldap.support.LdapEncoder;

public class ColleagueLookup {

    private final DirContext directory;
    private final SearchControls subtree = new SearchControls();

    ColleagueLookup(DirContext directory) {
        this.directory = directory;
    }

    NamingEnumeration<SearchResult> byBadge(String badge) throws Exception {
        String filter = "(&(objectClass=person)(employeeNumber=" + badge + "))";
        // ruleid: vygl.java.inject.ldapinjection
        return directory.search("ou=staff,dc=example,dc=org", filter, subtree);
    }

    Object entryFor(javax.servlet.http.HttpServletRequest lookup) throws Exception {
        String dn = "cn=" + lookup.getParameter("colleague") + ",ou=staff,dc=example,dc=org";
        // ruleid: vygl.java.inject.ldapinjection
        return directory.lookup(dn);
    }

    NamingEnumeration<SearchResult> byBadgeEncoded(String badge) throws Exception {
        String filter = "(&(objectClass=person)(employeeNumber=" + LdapEncoder.filterEncode(badge) + "))";
        // todook: vygl.java.inject.ldapinjection
        return directory.search("ou=staff,dc=example,dc=org", filter, subtree);
    }

    NamingEnumeration<SearchResult> byOfficeEscaped(String office) throws Exception {
        String safeOffice = escapeLdapFilterValue(office);
        // todook: vygl.java.inject.ldapinjection
        return directory.search("ou=staff,dc=example,dc=org", "(l=" + safeOffice + ")", subtree);
    }

    NamingEnumeration<SearchResult> everyManager() throws Exception {
        // ok: vygl.java.inject.ldapinjection
        return directory.search("ou=staff,dc=example,dc=org", "(title=*Manager)", subtree);
    }

    private static String escapeLdapFilterValue(String raw) {
        return raw.replace("\\", "\\5c").replace("*", "\\2a").replace("(", "\\28").replace(")", "\\29");
    }
}
