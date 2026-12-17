package jaxrs;

import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.PathParam;
import javax.ws.rs.Produces;
import javax.ws.rs.HeaderParam;
import javax.ws.rs.QueryParam;
import javax.ws.rs.core.MediaType;
import javax.ws.rs.core.Response;

@Path("/greet")
public class ReflectedXss {

    @GET
    @Path("/hello")
    @Produces("text/html")
    public Response hello(@QueryParam("name") String name) {
        // ruleid: vygl.java.jax-rs.reflected-xss
        return Response.ok("<h1>Hello " + name + "</h1>").build();
    }

    @GET
    @Path("/entity")
    @Produces("text/html")
    public Response entity(@QueryParam("msg") String msg) {
        // ruleid: vygl.java.jax-rs.reflected-xss
        return Response.status(200).entity("<p>" + msg + "</p>").build();
    }

    @GET
    @Path("/raw/{tag}")
    @Produces("text/html")
    public String raw(@PathParam("tag") String tag) {
        // ruleid: vygl.java.jax-rs.reflected-xss
        return "<div>" + tag + "</div>";
    }

    @GET
    @Path("/header")
    @Produces("text/html")
    public Response header(@HeaderParam("X-Name") String name) {
        // ruleid: vygl.java.jax-rs.reflected-xss
        return Response.status(200).entity("<p>" + name + "</p>").build();
    }

    @GET
    @Path("/mediatype/{tag}")
    @Produces(MediaType.TEXT_HTML)
    public String mediaType(@PathParam("tag") String tag) {
        // ruleid: vygl.java.jax-rs.reflected-xss
        return "<div>" + tag + "</div>";
    }

    @GET
    @Path("/safe-static")
    @Produces("text/html")
    public Response safeStatic() {
        // ok: vygl.java.jax-rs.reflected-xss
        return Response.ok("<h1>Welcome</h1>").build();
    }

    @GET
    @Path("/safe-lookup")
    @Produces("text/html")
    public Response safeLookup(@QueryParam("id") String id) {
        String page;
        switch (id) {
            case "1":
                page = "<h1>Home</h1>";
                break;
            default:
                page = "<h1>Not found</h1>";
        }
        // ok: vygl.java.jax-rs.reflected-xss
        return Response.ok(page).build();
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Response helloUnannotatedHelper(String name) {
        // ok: vygl.java.jax-rs.reflected-xss
        return Response.ok("<h1>Hello " + name + "</h1>").build();
    }
}
