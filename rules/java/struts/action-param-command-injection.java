package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import javax.servlet.http.HttpServletRequest;

public class DiagnosticsAction extends ActionSupport {

    private String host;

    public String getHost() {
        return host;
    }

    public void setHost(String host) {
        this.host = host;
    }

    public void pingFromField() throws Exception {
        // ruleid: vygl.java.struts.action-param-command-injection
        Runtime.getRuntime().exec("ping -c 1 " + getHost());
    }

    public void execFromRequest(HttpServletRequest req) throws Exception {
        String cmd = req.getParameter("cmd");
        // ruleid: vygl.java.struts.action-param-command-injection
        Runtime.getRuntime().exec(cmd);
    }

    public void builderFromRequest(HttpServletRequest req) throws Exception {
        String tool = req.getParameter("tool");
        // ruleid: vygl.java.struts.action-param-command-injection
        new ProcessBuilder(tool, "--scan").start();
    }

    public void safeFixedCommand() throws Exception {
        // ok: vygl.java.struts.action-param-command-injection
        Runtime.getRuntime().exec("uptime");
    }

    // Variant matrix: every DKB sink overload/wrapper must fire from action input.
    public void sinkVariants(HttpServletRequest req) throws Exception {
        String p = req.getParameter("p");
        Runtime rt = Runtime.getRuntime();

        // Runtime.exec overloads
        // ruleid: vygl.java.struts.action-param-command-injection
        rt.exec("ping " + p);
        // ruleid: vygl.java.struts.action-param-command-injection
        rt.exec(new String[]{"sh", "-c", p});
        // ruleid: vygl.java.struts.action-param-command-injection
        rt.exec(p, new String[]{"PATH=/bin"});
        // ruleid: vygl.java.struts.action-param-command-injection
        rt.exec(new String[]{"sh", "-c", p}, new String[]{}, new java.io.File("/tmp"));

        // ProcessBuilder ctor + command() + start() + startPipeline()
        // ruleid: vygl.java.struts.action-param-command-injection
        ProcessBuilder pb = new ProcessBuilder("sh", "-c", p);
        // ruleid: vygl.java.struts.action-param-command-injection
        pb.command("sh", "-c", p);
        // ruleid: vygl.java.struts.action-param-command-injection
        pb.start();
        // ruleid: vygl.java.struts.action-param-command-injection
        ProcessBuilder.startPipeline(java.util.Arrays.asList(new ProcessBuilder("sh", "-c", p)));

        // Apache Commons Exec
        // ruleid: vygl.java.struts.action-param-command-injection
        org.apache.commons.exec.CommandLine cl = org.apache.commons.exec.CommandLine.parse("ping " + p);
        org.apache.commons.exec.DefaultExecutor ex = new org.apache.commons.exec.DefaultExecutor();
        // ruleid: vygl.java.struts.action-param-command-injection
        ex.execute(cl);
        org.apache.commons.exec.CommandLine cl2 = org.apache.commons.exec.CommandLine.parse("ping");
        // ruleid: vygl.java.struts.action-param-command-injection
        cl2.addArgument(p);
        // ruleid: vygl.java.struts.action-param-command-injection
        cl2.addArguments("a " + p);

        // zt-exec
        // ruleid: vygl.java.struts.action-param-command-injection
        org.zeroturnaround.exec.ProcessExecutor pe = new org.zeroturnaround.exec.ProcessExecutor("sh", "-c", p);
        // ruleid: vygl.java.struts.action-param-command-injection
        pe.command("sh", "-c", p);
        // ruleid: vygl.java.struts.action-param-command-injection
        pe.commandSplit("ping " + p);

        // Groovy String.execute()
        String gcmd = "ping " + p;
        // ruleid: vygl.java.struts.action-param-command-injection
        gcmd.execute();
    }

    // Field-backed source (ParametersInterceptor) into the full sink matrix.
    public void fieldSink() throws Exception {
        String h = getHost();
        // ruleid: vygl.java.struts.action-param-command-injection
        new ProcessBuilder("sh", "-c", h).start();
    }
}
