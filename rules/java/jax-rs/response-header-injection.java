package jaxrs;

import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.core.MultivaluedMap;
import javax.ws.rs.core.Response;

@Path("/headers")
public class ResponseHeaderInjection {

    @GET
    @Path("/echo")
    public Response echo(@QueryParam("lang") String lang) {
        // ruleid: vygl.java.jax-rs.response-header-injection
        return Response.ok().header("Content-Language", lang).build();
    }

    @GET
    @Path("/track")
    public Response track(@QueryParam("ref") String ref, MultivaluedMap<String, Object> headers) {
        // ruleid: vygl.java.jax-rs.response-header-injection
        headers.add("X-Referrer", ref);
        return Response.ok().build();
    }

    @GET
    @Path("/safe-fixed")
    public Response safeFixed() {
        // ok: vygl.java.jax-rs.response-header-injection
        return Response.ok().header("Content-Language", "en").build();
    }

    @GET
    @Path("/safe-allowlist")
    public Response safeAllowlist(@QueryParam("lang") String lang) {
        String value;
        switch (lang) {
            case "fr":
                value = "fr";
                break;
            default:
                value = "en";
        }
        // ok: vygl.java.jax-rs.response-header-injection
        return Response.ok().header("Content-Language", value).build();
    }
}
