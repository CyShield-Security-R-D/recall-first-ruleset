package ldap;

import com.unboundid.ldap.sdk.Filter;
import com.unboundid.ldap.sdk.LDAPConnection;
import com.unboundid.ldap.sdk.SearchRequest;
import com.unboundid.ldap.sdk.SearchScope;
import javax.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestParam;

public class LdapSdkInjection {

    private LDAPConnection conn;
    private netscape.ldap.LDAPConnection nsConn;
    private com.novell.ldap.LDAPConnection novellConn;

    public void unboundidServlet(HttpServletRequest request) throws Exception {
        String user = request.getParameter("user");
        // ruleid: vygl.java.ldap.ldap-sdk-injection
        Filter f = Filter.create("(uid=" + user + ")");
        // ruleid: vygl.java.ldap.ldap-sdk-injection
        conn.search("ou=people,dc=example,dc=com", SearchScope.SUB, "(uid=" + user + ")");
        // ruleid: vygl.java.ldap.ldap-sdk-injection
        SearchRequest req = new SearchRequest("ou=people", SearchScope.SUB, "(uid=" + user + ")");
    }

    @GetMapping("/novell")
    public void novellSpring(@RequestParam String user) throws Exception {
        // ruleid: vygl.java.ldap.ldap-sdk-injection
        novellConn.search("ou=people", com.novell.ldap.LDAPConnection.SCOPE_SUB,
                "(uid=" + user + ")", null, false);
    }

    public void netscapeServlet(HttpServletRequest request) throws Exception {
        String user = request.getParameter("user");
        // ruleid: vygl.java.ldap.ldap-sdk-injection
        nsConn.search("ou=people", netscape.ldap.LDAPv2.SCOPE_SUB,
                "(uid=" + user + ")", null, false);
    }

    public void apacheDirectory(HttpServletRequest request) throws Exception {
        String user = request.getParameter("user");
        org.apache.directory.api.ldap.model.message.SearchRequestImpl sr =
                new org.apache.directory.api.ldap.model.message.SearchRequestImpl();
        // ruleid: vygl.java.ldap.ldap-sdk-injection
        sr.setFilter("(uid=" + user + ")");
    }

    public void safeUsage() throws Exception {
        // ok: vygl.java.ldap.ldap-sdk-injection
        Filter f = Filter.create("(uid=admin)");
        // ok: vygl.java.ldap.ldap-sdk-injection
        conn.search("ou=people,dc=example,dc=com", SearchScope.SUB, "(objectClass=*)");
    }

    public void safeEscaped(HttpServletRequest request) throws Exception {
        String user = request.getParameter("user");
        String safe = Filter.encodeValue(user);
        // ok: vygl.java.ldap.ldap-sdk-injection
        Filter f = Filter.create("(uid=" + safe + ")");
    }
}
