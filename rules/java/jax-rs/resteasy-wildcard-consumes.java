package fixtures.library;

import javax.ws.rs.Consumes;
import javax.ws.rs.DELETE;
import javax.ws.rs.POST;
import javax.ws.rs.PUT;
import javax.ws.rs.Path;
import javax.ws.rs.core.MediaType;

@Path("/loans")
public class LoanDeskResource {

    @POST
    // ruleid: vygl.java.jax-rs.resteasy-wildcard-consumes
    @Consumes("*/*")
    public String openLoan(String rawBody) {
        return "loan opened: " + rawBody.length();
    }

    @PUT
    @Path("/{loanId}")
    // ruleid: vygl.java.jax-rs.resteasy-wildcard-consumes
    @Consumes({MediaType.WILDCARD})
    public String extendLoan(String rawBody) {
        return "loan extended";
    }

    @POST
    @Path("/returns")
    // ruleid: vygl.java.jax-rs.resteasy-wildcard-consumes
    @Consumes(javax.ws.rs.core.MediaType.WILDCARD)
    public String returnBook(String rawBody) {
        return "returned";
    }

    @POST
    @Path("/reservations")
    // ok: vygl.java.jax-rs.resteasy-wildcard-consumes
    @Consumes(MediaType.APPLICATION_XML)
    public String reserve(String rawBody) {
        return "reserved";
    }

    @PUT
    @Path("/notes")
    // ok: vygl.java.jax-rs.resteasy-wildcard-consumes
    @Consumes({"application/json", "text/plain"})
    public String annotate(String rawBody) {
        return "noted";
    }

    @DELETE
    @Path("/{loanId}")
    public String cancel() {
        return "cancelled";
    }
}
