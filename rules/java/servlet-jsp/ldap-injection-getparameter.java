import java.io.IOException;
import java.util.Hashtable;
import java.util.List;
import javax.naming.Context;
import javax.naming.NamingEnumeration;
import javax.naming.NamingException;
import javax.naming.directory.DirContext;
import javax.naming.directory.InitialDirContext;
import javax.naming.directory.SearchControls;
import javax.naming.directory.SearchResult;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.owasp.esapi.ESAPI;
import org.springframework.ldap.core.AttributesMapper;
import org.springframework.ldap.core.LdapTemplate;
import org.springframework.ldap.support.LdapEncoder;
import com.unboundid.ldap.sdk.LDAPConnection;
import com.unboundid.ldap.sdk.LDAPException;
import com.unboundid.ldap.sdk.SearchScope;

// Internal staff directory: colleagues search by surname, team or e-mail address and the
// servlet queries the company directory server.
public class StaffDirectoryServlet extends HttpServlet {

    private static final String PEOPLE_BASE = "ou=people,dc=example,dc=test";
    private static final String TEAMS_BASE = "ou=teams,dc=example,dc=test";

    private DirContext staffDirectory;
    private LdapTemplate ldapTemplate;
    private LDAPConnection badgeServer;
    private StaffIndex staffIndex;

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String surname = request.getParameter("surname");
        SearchControls scope = new SearchControls();
        scope.setSearchScope(SearchControls.SUBTREE_SCOPE);
        String byName = "(&(objectClass=inetOrgPerson)(sn=" + surname + "))";
        try {
            // ruleid: vygl.java.servlet-jsp.ldap-injection-getparameter
            NamingEnumeration<SearchResult> people = staffDirectory.search(PEOPLE_BASE, byName, scope);
            while (people.hasMore()) {
                response.getWriter().println(people.next().getName());
            }
        } catch (NamingException e) {
            response.sendError(HttpServletResponse.SC_BAD_GATEWAY);
        }
    }

    Object teamEntry(HttpServletRequest request) throws NamingException {
        String team = request.getHeader("X-Team");
        Hashtable<String, String> env = new Hashtable<>();
        env.put(Context.INITIAL_CONTEXT_FACTORY, "com.sun.jndi.ldap.LdapCtxFactory");
        env.put(Context.PROVIDER_URL, "ldap://ldap.example.test:389");
        DirContext teamCtx = new InitialDirContext(env);
        // ruleid: vygl.java.servlet-jsp.ldap-injection-getparameter
        return teamCtx.lookup("cn=" + team + "," + TEAMS_BASE);
    }

    List<String> byEmail(HttpServletRequest request) {
        String mail = request.getParameter("mail");
        AttributesMapper<String> displayName = attrs -> (String) attrs.get("displayName").get();
        // ruleid: vygl.java.servlet-jsp.ldap-injection-getparameter
        return ldapTemplate.search("", "(mail=" + mail + ")", displayName);
    }

    int badgeHolders(HttpServletRequest request) throws LDAPException {
        String badgeId = request.getParameter("badge");
        // ruleid: vygl.java.servlet-jsp.ldap-injection-getparameter
        return badgeServer.search(PEOPLE_BASE, SearchScope.SUB, "(employeeNumber=" + badgeId + ")").getEntryCount();
    }

    NamingEnumeration<SearchResult> escapedWithEsapi(HttpServletRequest request) throws NamingException {
        String surname = request.getParameter("surname");
        String safeSurname = ESAPI.encoder().encodeForLDAP(surname);
        // ok: vygl.java.servlet-jsp.ldap-injection-getparameter
        return staffDirectory.search(PEOPLE_BASE, "(sn=" + safeSurname + ")", new SearchControls());
    }

    List<String> escapedWithSpring(HttpServletRequest request) {
        String mail = request.getParameter("mail");
        String encodedMail = LdapEncoder.filterEncode(mail);
        AttributesMapper<String> uid = attrs -> (String) attrs.get("uid").get();
        // ok: vygl.java.servlet-jsp.ldap-injection-getparameter
        return ldapTemplate.search("", "(mail=" + encodedMail + ")", uid);
    }

    NamingEnumeration<SearchResult> allTeams(HttpServletRequest request) throws NamingException {
        log("team list requested from " + request.getParameter("page"));
        // ok: vygl.java.servlet-jsp.ldap-injection-getparameter
        return staffDirectory.search(TEAMS_BASE, "(objectClass=groupOfNames)", new SearchControls());
    }

    List<String> localIndex(HttpServletRequest request) {
        String surname = request.getParameter("surname");
        // todook: vygl.java.servlet-jsp.ldap-injection-getparameter
        return staffIndex.search(surname, 20);
    }

    // The {0} placeholder overload is recommended by the message itself (the provider escapes
    // filterArgs), but any tainted argument to search() is reported.
    NamingEnumeration<SearchResult> placeholderFilter(HttpServletRequest request) throws NamingException {
        String surname = request.getParameter("surname");
        Object[] filterArgs = new Object[] {surname};
        // todook: vygl.java.servlet-jsp.ldap-injection-getparameter
        return staffDirectory.search(PEOPLE_BASE, "(&(objectClass=inetOrgPerson)(sn={0}))", filterArgs, new SearchControls());
    }

    interface StaffIndex {
        List<String> search(String term, int limit);
    }
}
