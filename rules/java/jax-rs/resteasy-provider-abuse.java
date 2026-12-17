package fixtures.shipping;

import javax.ws.rs.Consumes;
import javax.ws.rs.GET;
import javax.ws.rs.POST;
import javax.ws.rs.PUT;
import javax.ws.rs.Path;
import javax.ws.rs.core.MediaType;

@Path("/parcels")
public class ParcelEndpoint {

    // Any content type is accepted, so RESTEasy picks whichever provider fits the header.
    // ruleid: vygl.java.jax-rs.resteasy-provider-abuse
    @POST
    @Consumes("*/*")
    public String registerParcel(ParcelDto incoming) {
        return "registered " + incoming.trackingCode;
    }

    // Same problem expressed with the constant and the annotations swapped around.
    // ruleid: vygl.java.jax-rs.resteasy-provider-abuse
    @Consumes(MediaType.WILDCARD)
    @PUT
    public String replaceParcel(ParcelDto incoming) {
        return "replaced " + incoming.trackingCode;
    }

    // Array form of the wildcard.
    // ruleid: vygl.java.jax-rs.resteasy-provider-abuse
    @POST
    @Consumes({ "*/*" })
    public String bulkImport(byte[] payload) {
        return "imported " + payload.length + " bytes";
    }

    // The body is restricted to JSON, only the JSON provider is reachable.
    // ok: vygl.java.jax-rs.resteasy-provider-abuse
    @POST
    @Consumes(MediaType.APPLICATION_JSON)
    public String registerJsonParcel(ParcelDto incoming) {
        return "registered " + incoming.trackingCode;
    }

    // A wildcard on a read-only verb has no request entity to unmarshal.
    // ok: vygl.java.jax-rs.resteasy-provider-abuse
    @GET
    @Consumes("*/*")
    public String listParcels() {
        return "[]";
    }

    public static class ParcelDto {
        public String trackingCode;
    }
}
