package jaxrs;

import javax.annotation.security.PermitAll;
import javax.annotation.security.RolesAllowed;
import javax.ws.rs.DELETE;
import javax.ws.rs.GET;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.PathParam;
import javax.ws.rs.core.Response;

@Path("/accounts")
public class PermitAllMutation {

    // ruleid: vygl.java.jax-rs.permit-all-mutation
    @PermitAll
    @POST
    @Path("/create")
    public Response create() {
        return Response.ok().build();
    }

    // ruleid: vygl.java.jax-rs.permit-all-mutation
    @PermitAll
    @DELETE
    @Path("/{id}")
    public Response delete(@PathParam("id") String id) {
        return Response.noContent().build();
    }

    // ok: vygl.java.jax-rs.permit-all-mutation
    @PermitAll
    @GET
    @Path("/health")
    public Response health() {
        return Response.ok("ok").build();
    }

    // ok: vygl.java.jax-rs.permit-all-mutation
    @RolesAllowed("admin")
    @DELETE
    @Path("/secure/{id}")
    public Response secureDelete(@PathParam("id") String id) {
        return Response.noContent().build();
    }
}
