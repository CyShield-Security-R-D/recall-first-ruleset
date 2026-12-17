package jaxrs;

import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.client.Client;
import javax.ws.rs.client.ClientBuilder;

@Path("/proxy")
public class ClientSsrf {

    private final Client client = ClientBuilder.newClient();

    @GET
    @Path("/fetch")
    public String fetch(@QueryParam("url") String url) {
        // ruleid: vygl.java.jax-rs.client-ssrf
        return client.target(url).request().get(String.class);
    }

    @GET
    @Path("/fetch-path")
    public String fetchPath(@QueryParam("endpoint") String endpoint) {
        // ruleid: vygl.java.jax-rs.client-ssrf
        return client.target("https://api.internal").path(endpoint).request().get(String.class);
    }

    @GET
    @Path("/safe-fixed")
    public String safeFixed(@QueryParam("id") String id) {
        // ok: vygl.java.jax-rs.client-ssrf
        return client.target("https://api.internal/items").request().get(String.class);
    }

    @GET
    @Path("/safe-allowlist")
    public String safeAllowlist(@QueryParam("svc") String svc) {
        String base;
        switch (svc) {
            case "billing":
                base = "https://billing.internal";
                break;
            default:
                base = "https://default.internal";
        }
        // ok: vygl.java.jax-rs.client-ssrf
        return client.target(base).request().get(String.class);
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private String fetchUnannotatedHelper(String url) {
        // ok: vygl.java.jax-rs.client-ssrf
        return client.target(url).request().get(String.class);
    }
}
