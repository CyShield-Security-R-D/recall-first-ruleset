package jaxrs;

import java.util.regex.Pattern;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;

@Path("/match")
public class RegexInjection {

    @GET
    @Path("/compile")
    public boolean compile(@QueryParam("pattern") String pattern, @QueryParam("input") String input) {
        // ruleid: vygl.java.jax-rs.regex-injection
        Pattern p = Pattern.compile(pattern);
        return p.matcher(input).matches();
    }

    @GET
    @Path("/matches")
    public boolean matches(@QueryParam("re") String re) {
        String data = "fixed-value";
        // ruleid: vygl.java.jax-rs.regex-injection
        return data.matches(re);
    }

    @GET
    @Path("/safe-fixed")
    public boolean safeFixed(@QueryParam("input") String input) {
        // ok: vygl.java.jax-rs.regex-injection
        Pattern p = Pattern.compile("^[a-z0-9]+$");
        return p.matcher(input).matches();
    }

    @GET
    @Path("/safe-input-matched")
    public boolean safeInputMatched(@QueryParam("input") String input) {
        // ok: vygl.java.jax-rs.regex-injection
        return input.matches("^[a-z0-9]+$");
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private boolean matchesUnannotatedHelper(String re) {
        String data = "fixed-value";
        // ok: vygl.java.jax-rs.regex-injection
        return data.matches(re);
    }
}
