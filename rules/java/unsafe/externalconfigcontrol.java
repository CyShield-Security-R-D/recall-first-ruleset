package fixtures.tenants;

import java.util.Map;
import javax.servlet.http.HttpServletRequest;

public class TenantCatalogSwitch {

    private static final Map<String, String> KNOWN_TENANTS = Map.of("acme", "tenant_acme", "globex", "tenant_globex");

    private final java.sql.Connection db;

    public TenantCatalogSwitch(java.sql.Connection tenantDb) {
        this.db = tenantDb;
    }

    // The browser decides which database catalog the session works on.
    public void switchDirect(HttpServletRequest web) throws Exception {
        // ruleid: vygl.java.unsafe.externalconfigcontrol
        String wantedCatalog = web.getParameter("tenant");
        db.setCatalog(wantedCatalog);
    }

    public void switchAfterLogging(HttpServletRequest web) throws Exception {
        String chosen;
        // ruleid: vygl.java.unsafe.externalconfigcontrol
        chosen = web.getParameter("workspace");
        System.out.println("switching workspace");
        db.setAutoCommit(false);
        db.setCatalog(chosen);
    }

    // The parameter is only a lookup key; the catalog name comes from a fixed table.
    public void switchViaAllowList(HttpServletRequest web) throws Exception {
        // ok: vygl.java.unsafe.externalconfigcontrol
        String tenantKey = web.getParameter("tenant");
        String mapped = KNOWN_TENANTS.getOrDefault(tenantKey, "tenant_default");
        db.setCatalog(mapped);
    }

    // Catalog fixed in code.
    public void switchToReporting() throws Exception {
        // ok: vygl.java.unsafe.externalconfigcontrol
        db.setCatalog("reporting");
    }
}
