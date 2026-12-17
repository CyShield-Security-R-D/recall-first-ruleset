package jaxrs;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.core.Response;

@Path("/audit")
public class LogInjection {

    private static final Logger log = LoggerFactory.getLogger(LogInjection.class);

    @GET
    @Path("/login")
    public Response login(@QueryParam("user") String user) {
        // ruleid: vygl.java.jax-rs.log-injection
        log.info("login attempt for user " + user);
        return Response.ok().build();
    }

    @GET
    @Path("/access")
    public Response access(@QueryParam("res") String res) {
        // ruleid: vygl.java.jax-rs.log-injection
        log.warn("access to " + res + " requested");
        return Response.ok().build();
    }

    @GET
    @Path("/safe-param")
    public Response safeParam(@QueryParam("user") String user) {
        // ok: vygl.java.jax-rs.log-injection
        log.info("login attempt for user {}", user.replaceAll("[\\r\\n]", "_"));
        return Response.ok().build();
    }

    @GET
    @Path("/safe-fixed")
    public Response safeFixed() {
        // ok: vygl.java.jax-rs.log-injection
        log.info("health check ok");
        return Response.ok().build();
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Response loginUnannotatedHelper(String user) {
        // ok: vygl.java.jax-rs.log-injection
        log.info("login attempt for user " + user);
        return Response.ok().build();
    }
}
