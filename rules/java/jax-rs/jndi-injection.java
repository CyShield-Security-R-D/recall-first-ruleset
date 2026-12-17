package jaxrs;

import javax.naming.Context;
import javax.naming.InitialContext;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;

@Path("/jndi")
public class JndiInjection {

    @GET
    @Path("/lookup")
    public Object lookup(@QueryParam("name") String name) throws Exception {
        Context ctx = new InitialContext();
        // ruleid: vygl.java.jax-rs.jndi-injection
        return ctx.lookup(name);
    }

    @GET
    @Path("/lookup-link")
    public Object lookupLink(@QueryParam("res") String res) throws Exception {
        InitialContext ctx = new InitialContext();
        // ruleid: vygl.java.jax-rs.jndi-injection
        return ctx.lookup("java:comp/env/" + res);
    }

    @GET
    @Path("/safe-fixed")
    public Object safeFixed() throws Exception {
        Context ctx = new InitialContext();
        // ok: vygl.java.jax-rs.jndi-injection
        return ctx.lookup("java:comp/env/jdbc/main");
    }

    @GET
    @Path("/safe-allowlist")
    public Object safeAllowlist(@QueryParam("ds") String ds) throws Exception {
        Context ctx = new InitialContext();
        String name;
        switch (ds) {
            case "main":
                name = "java:comp/env/jdbc/main";
                break;
            default:
                name = "java:comp/env/jdbc/readonly";
        }
        // ok: vygl.java.jax-rs.jndi-injection
        return ctx.lookup(name);
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Object lookupUnannotatedHelper(String name) throws Exception {
        Context ctx = new InitialContext();
        // ok: vygl.java.jax-rs.jndi-injection
        return ctx.lookup(name);
    }
}
