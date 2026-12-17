package jaxrs;

import javax.naming.directory.DirContext;
import javax.naming.directory.SearchControls;
import javax.naming.directory.SearchResult;
import javax.naming.ldap.LdapContext;
import javax.naming.NamingEnumeration;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.HeaderParam;
import javax.ws.rs.CookieParam;
import org.springframework.ldap.core.LdapTemplate;

@Path("/dir")
public class LdapInjection {

    private DirContext ctx;
    private LdapContext ldapCtx;
    private LdapTemplate template;

    @GET
    @Path("/search")
    public NamingEnumeration<SearchResult> search(@QueryParam("user") String user) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.jax-rs.ldap-injection
        return ctx.search("ou=people", "(uid=" + user + ")", sc);
    }

    @GET
    @Path("/search-base")
    public NamingEnumeration<SearchResult> searchBase(@QueryParam("dn") String dn) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.jax-rs.ldap-injection
        return ctx.search(dn, "(objectClass=*)", sc);
    }

    @GET
    @Path("/ldapctx")
    public NamingEnumeration<SearchResult> ldapCtxSearch(@HeaderParam("X-User") String user) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.jax-rs.ldap-injection
        return ldapCtx.search("ou=people", "(cn=" + user + ")", sc);
    }

    @GET
    @Path("/lookup")
    public Object lookup(@QueryParam("dn") String dn) throws Exception {
        // ruleid: vygl.java.jax-rs.ldap-injection
        return ctx.lookup("uid=" + dn + ",ou=people");
    }

    @GET
    @Path("/spring-search")
    public Object springSearch(@CookieParam("uid") String uid) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.jax-rs.ldap-injection
        return template.search("ou=people", "(uid=" + uid + ")", sc);
    }

    @GET
    @Path("/spring-lookup")
    public Object springLookup(@QueryParam("dn") String dn) throws Exception {
        // ruleid: vygl.java.jax-rs.ldap-injection
        return template.lookup("uid=" + dn);
    }

    @GET
    @Path("/safe-fixed")
    public NamingEnumeration<SearchResult> safeFixed() throws Exception {
        SearchControls sc = new SearchControls();
        // ok: vygl.java.jax-rs.ldap-injection
        return ctx.search("ou=people", "(uid=admin)", sc);
    }

    @GET
    @Path("/safe-allowlist")
    public NamingEnumeration<SearchResult> safeAllowlist(@QueryParam("dept") String dept) throws Exception {
        SearchControls sc = new SearchControls();
        String filter;
        switch (dept) {
            case "eng":
                filter = "(ou=engineering)";
                break;
            default:
                filter = "(ou=other)";
        }
        // ok: vygl.java.jax-rs.ldap-injection
        return ctx.search("ou=groups", filter, sc);
    }
}
