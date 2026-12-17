package jaxrs;

import javax.script.ScriptEngine;
import javax.script.ScriptEngineManager;
import javax.ws.rs.GET;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.FormParam;

@Path("/calc")
public class ScriptInjection {

    private final ScriptEngine engine = new ScriptEngineManager().getEngineByName("nashorn");

    @POST
    @Path("/eval")
    public Object eval(@FormParam("expr") String expr) throws Exception {
        // ruleid: vygl.java.jax-rs.script-injection
        return engine.eval(expr);
    }

    @GET
    @Path("/run")
    public Object run(@QueryParam("formula") String formula) throws Exception {
        // ruleid: vygl.java.jax-rs.script-injection
        return engine.eval("var r = " + formula + ";");
    }

    @GET
    @Path("/safe-fixed")
    public Object safeFixed() throws Exception {
        // ok: vygl.java.jax-rs.script-injection
        return engine.eval("1 + 1");
    }

    @GET
    @Path("/safe-allowlist")
    public Object safeAllowlist(@QueryParam("op") String op) throws Exception {
        String script;
        switch (op) {
            case "double":
                script = "2 * 21";
                break;
            default:
                script = "0";
        }
        // ok: vygl.java.jax-rs.script-injection
        return engine.eval(script);
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Object evalUnannotatedHelper(String expr) throws Exception {
        // ok: vygl.java.jax-rs.script-injection
        return engine.eval(expr);
    }
}
