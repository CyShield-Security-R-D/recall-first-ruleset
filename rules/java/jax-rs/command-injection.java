package jaxrs;

import javax.ws.rs.CookieParam;
import javax.ws.rs.FormParam;
import javax.ws.rs.GET;
import javax.ws.rs.HeaderParam;
import javax.ws.rs.POST;
import javax.ws.rs.Path;
import javax.ws.rs.PathParam;
import javax.ws.rs.QueryParam;

@Path("/admin")
public class CommandInjection {

    @GET
    @Path("/ping")
    public Process ping(@QueryParam("host") String host) throws Exception {
        // ruleid: vygl.java.jax-rs.command-injection
        return Runtime.getRuntime().exec("ping -c 1 " + host);
    }

    @GET
    @Path("/exec-array")
    public Process execArray(@QueryParam("arg") String arg) throws Exception {
        String[] cmd = {"/bin/sh", "-c", "report " + arg};
        // ruleid: vygl.java.jax-rs.command-injection
        return Runtime.getRuntime().exec(cmd);
    }

    @POST
    @Path("/build")
    public Process build(@QueryParam("cmd") String cmd) throws Exception {
        // ruleid: vygl.java.jax-rs.command-injection
        ProcessBuilder pb = new ProcessBuilder("/bin/sh", "-c", cmd);
        // ruleid: vygl.java.jax-rs.command-injection
        return pb.start();
    }

    @POST
    @Path("/build-command")
    public void buildCommand(@PathParam("tool") String tool) {
        ProcessBuilder pb = new ProcessBuilder();
        // ruleid: vygl.java.jax-rs.command-injection
        pb.command("/usr/bin/" + tool, "--run");
    }

    @GET
    @Path("/exec-overloads")
    public void execOverloads(@HeaderParam("h") String h) throws Exception {
        Runtime rt = Runtime.getRuntime();
        // ruleid: vygl.java.jax-rs.command-injection
        rt.exec("ping " + h);
        // ruleid: vygl.java.jax-rs.command-injection
        rt.exec(new String[]{"sh", "-c", h});
        // ruleid: vygl.java.jax-rs.command-injection
        rt.exec(h, new String[]{"PATH=/bin"});
        // ruleid: vygl.java.jax-rs.command-injection
        rt.exec(new String[]{"sh", "-c", h}, new String[]{}, new java.io.File("/tmp"));
    }

    @POST
    @Path("/start")
    public void startVariants(@FormParam("f") String f) throws Exception {
        // ruleid: vygl.java.jax-rs.command-injection
        ProcessBuilder pb = new ProcessBuilder("sh", "-c", f);
        // ruleid: vygl.java.jax-rs.command-injection
        pb.start();
        // ruleid: vygl.java.jax-rs.command-injection
        new ProcessBuilder("sh", "-c", f).start();
        // ruleid: vygl.java.jax-rs.command-injection
        ProcessBuilder.startPipeline(java.util.Arrays.asList(new ProcessBuilder("sh", "-c", f)));
    }

    @GET
    @Path("/commons")
    public void commonsExec(@QueryParam("q") String q) throws Exception {
        // ruleid: vygl.java.jax-rs.command-injection
        org.apache.commons.exec.CommandLine cl = org.apache.commons.exec.CommandLine.parse("ping " + q);
        org.apache.commons.exec.DefaultExecutor ex = new org.apache.commons.exec.DefaultExecutor();
        // ruleid: vygl.java.jax-rs.command-injection
        ex.execute(cl);
    }

    @GET
    @Path("/zt")
    public void ztExec(@QueryParam("q") String q) throws Exception {
        // ruleid: vygl.java.jax-rs.command-injection
        org.zeroturnaround.exec.ProcessExecutor pe = new org.zeroturnaround.exec.ProcessExecutor("sh", "-c", q);
        // ruleid: vygl.java.jax-rs.command-injection
        pe.command("sh", "-c", q);
        // ruleid: vygl.java.jax-rs.command-injection
        pe.commandSplit("ping " + q);
    }

    @GET
    @Path("/commons-args")
    public void commonsArgs(@QueryParam("q") String q) throws Exception {
        org.apache.commons.exec.CommandLine cl = org.apache.commons.exec.CommandLine.parse("ping");
        // ruleid: vygl.java.jax-rs.command-injection
        cl.addArgument(q);
        // ruleid: vygl.java.jax-rs.command-injection
        cl.addArguments("a " + q);
    }

    @GET
    @Path("/groovy")
    public void groovyExec(@QueryParam("q") String q) throws Exception {
        String cmd = "ping " + q;
        // ruleid: vygl.java.jax-rs.command-injection
        cmd.execute();
    }

    @GET
    @Path("/cookie")
    public Process cookieSink(@CookieParam("c") String c) throws Exception {
        // ruleid: vygl.java.jax-rs.command-injection
        return Runtime.getRuntime().exec("sh -c " + c);
    }

    @GET
    @Path("/safe-fixed")
    public Process safeFixed() throws Exception {
        // ok: vygl.java.jax-rs.command-injection
        return Runtime.getRuntime().exec("uptime");
    }

    @GET
    @Path("/safe-allowlist")
    public Process safeAllowlist(@QueryParam("action") String action) throws Exception {
        String program;
        switch (action) {
            case "status":
                program = "/usr/bin/systemctl-status";
                break;
            default:
                program = "/bin/true";
        }
        // The program is one of three constants selected by a switch on the request value:
        // an allow-list, no request data reaches the command. (This line was a ruleid while the
        // annotated-parameter source parsed as "any String expression" in the fixture engine.)
        // ok: vygl.java.jax-rs.command-injection
        return new ProcessBuilder(program).start();
    }


    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Process pingUnannotatedHelper(String host) throws Exception {
        // ok: vygl.java.jax-rs.command-injection
        return Runtime.getRuntime().exec("ping -c 1 " + host);
    }
}
