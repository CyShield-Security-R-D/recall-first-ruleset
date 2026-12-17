package jaxrs;

import java.net.URI;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.core.Response;

@Path("/go")
public class OpenRedirect {

    @GET
    @Path("/redirect")
    public Response redirect(@QueryParam("url") String url) {
        // ruleid: vygl.java.jax-rs.open-redirect
        return Response.seeOther(URI.create(url)).build();
    }

    @GET
    @Path("/temp")
    public Response temp(@QueryParam("next") String next) {
        // ruleid: vygl.java.jax-rs.open-redirect
        return Response.temporaryRedirect(new URI(next)).build();
    }

    @GET
    @Path("/location")
    public Response location(@QueryParam("dest") String dest) {
        // ruleid: vygl.java.jax-rs.open-redirect
        return Response.status(302).location(URI.create(dest)).build();
    }

    @GET
    @Path("/safe-relative")
    public Response safeRelative(@QueryParam("page") String page) {
        String path;
        switch (page) {
            case "home":
                path = "/app/home";
                break;
            default:
                path = "/app/index";
        }
        // ok: vygl.java.jax-rs.open-redirect
        return Response.seeOther(URI.create(path)).build();
    }

    @GET
    @Path("/safe-const")
    public Response safeConst() {
        // ok: vygl.java.jax-rs.open-redirect
        return Response.seeOther(URI.create("/login")).build();
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Response redirectUnannotatedHelper(String url) {
        // ok: vygl.java.jax-rs.open-redirect
        return Response.seeOther(URI.create(url)).build();
    }
}
