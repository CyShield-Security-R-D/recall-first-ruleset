package spring;

import javax.naming.directory.DirContext;
import javax.naming.directory.SearchControls;
import javax.naming.ldap.LdapContext;
import org.springframework.ldap.core.LdapTemplate;
import org.springframework.ldap.query.LdapQueryBuilder;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class LdapInjectionController {

    private DirContext ctx;
    private LdapContext ldapCtx;
    private LdapTemplate template;

    @GetMapping("/search")
    public Object search(@RequestParam String user) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.spring.ldap-injection
        return ctx.search("ou=people", "(uid=" + user + ")", sc);
    }

    @GetMapping("/search-base/{dn}")
    public Object searchBase(@PathVariable String dn) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.spring.ldap-injection
        return ctx.search(dn, "(objectClass=*)", sc);
    }

    @GetMapping("/ldapctx")
    public Object ldapCtxSearch(@RequestHeader String user) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.spring.ldap-injection
        return ldapCtx.search("ou=people", "(cn=" + user + ")", sc);
    }

    @GetMapping("/lookup")
    public Object lookup(@RequestParam String dn) throws Exception {
        // ruleid: vygl.java.spring.ldap-injection
        return ctx.lookup("uid=" + dn + ",ou=people");
    }

    @GetMapping("/spring-search")
    public Object springSearch(@RequestParam String uid) throws Exception {
        SearchControls sc = new SearchControls();
        // ruleid: vygl.java.spring.ldap-injection
        return template.search("ou=people", "(uid=" + uid + ")", sc);
    }

    @GetMapping("/spring-lookup")
    public Object springLookup(@RequestParam String dn) throws Exception {
        // ruleid: vygl.java.spring.ldap-injection
        return template.lookup("uid=" + dn);
    }

    @GetMapping("/query-builder")
    public Object queryBuilder(@RequestParam String uid) throws Exception {
        // ruleid: vygl.java.spring.ldap-injection
        return template.search(LdapQueryBuilder.query().filter("(uid=" + uid + ")"));
    }

    @GetMapping("/safe-fixed")
    public Object safeFixed() throws Exception {
        SearchControls sc = new SearchControls();
        // ok: vygl.java.spring.ldap-injection
        return ctx.search("ou=people", "(uid=admin)", sc);
    }

    @GetMapping("/safe-allowlist")
    public Object safeAllowlist(@RequestParam String dept) throws Exception {
        SearchControls sc = new SearchControls();
        String filter;
        switch (dept) {
            case "eng":
                filter = "(ou=engineering)";
                break;
            default:
                filter = "(ou=other)";
        }
        // ok: vygl.java.spring.ldap-injection
        return ctx.search("ou=groups", filter, sc);
    }
}
