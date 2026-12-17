package com.example.web;

import org.springframework.web.bind.annotation.CookieValue;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RequestPart;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

@RestController
public class DiagnosticsController {

    // @RequestParam source -> Runtime.exec(String)
    @GetMapping("/ping")
    public Process ping(@RequestParam String host) throws Exception {
        // ruleid: vygl.java.spring.command-injection
        return Runtime.getRuntime().exec("ping -c 1 " + host);
    }

    // @PathVariable source -> ProcessBuilder ctor + start()
    @GetMapping("/run/{tool}")
    public void run(@PathVariable String tool) throws Exception {
        // ruleid: vygl.java.spring.command-injection
        ProcessBuilder pb = new ProcessBuilder("/usr/bin/" + tool, "--scan");
        // ruleid: vygl.java.spring.command-injection
        pb.start();
    }

    // @RequestHeader source -> exec array overload (shell -c makes args injectable)
    @GetMapping("/hdr")
    public void hdr(@RequestHeader("X-Cmd") String cmd) throws Exception {
        Runtime rt = Runtime.getRuntime();
        // ruleid: vygl.java.spring.command-injection
        rt.exec(new String[]{"sh", "-c", cmd});
        // ruleid: vygl.java.spring.command-injection
        rt.exec(cmd, new String[]{"PATH=/bin"});
        // ruleid: vygl.java.spring.command-injection
        rt.exec(new String[]{"sh", "-c", cmd}, new String[]{}, new java.io.File("/tmp"));
    }

    // @CookieValue source -> ProcessBuilder.command(...) + startPipeline
    @GetMapping("/cookie")
    public void cookie(@CookieValue("c") String c) throws Exception {
        ProcessBuilder pb = new ProcessBuilder();
        // ruleid: vygl.java.spring.command-injection
        pb.command("sh", "-c", c);
        // ruleid: vygl.java.spring.command-injection
        ProcessBuilder.startPipeline(java.util.Arrays.asList(new ProcessBuilder("sh", "-c", c)));
    }

    // @RequestBody source -> Apache Commons Exec
    @PostMapping("/commons")
    public void commons(@RequestBody String body) throws Exception {
        // ruleid: vygl.java.spring.command-injection
        org.apache.commons.exec.CommandLine cl = org.apache.commons.exec.CommandLine.parse("ping " + body);
        org.apache.commons.exec.DefaultExecutor ex = new org.apache.commons.exec.DefaultExecutor();
        // ruleid: vygl.java.spring.command-injection
        ex.execute(cl);
        org.apache.commons.exec.CommandLine cl2 = org.apache.commons.exec.CommandLine.parse("ping");
        // ruleid: vygl.java.spring.command-injection
        cl2.addArgument(body);
        // ruleid: vygl.java.spring.command-injection
        cl2.addArguments(body);
    }

    // @RequestPart / MultipartFile source -> zt-exec
    @PostMapping("/upload")
    public void upload(@RequestPart MultipartFile file) throws Exception {
        String name = file.getOriginalFilename();
        org.zeroturnaround.exec.ProcessExecutor pe = new org.zeroturnaround.exec.ProcessExecutor();
        // ruleid: vygl.java.spring.command-injection
        pe.command("sh", "-c", "convert " + name);
        // ruleid: vygl.java.spring.command-injection
        pe.commandSplit("convert " + name);
        // ruleid: vygl.java.spring.command-injection
        new org.zeroturnaround.exec.ProcessExecutor().command("sh", "-c", name).execute();
    }

    // @RequestParam source -> Groovy String.execute()
    @GetMapping("/groovy")
    public void groovy(@RequestParam String q) throws Exception {
        String cmd = "ping " + q;
        // ruleid: vygl.java.spring.command-injection
        cmd.execute();
    }

    // Raw servlet request injected into a Spring controller
    @GetMapping("/raw")
    public void raw(javax.servlet.http.HttpServletRequest request) throws Exception {
        String p = request.getParameter("p");
        // ruleid: vygl.java.spring.command-injection
        Runtime.getRuntime().exec("sh -c " + p);
    }

    // Safe: fixed command, no user input reaches the sink
    @GetMapping("/safe")
    public Process safe() throws Exception {
        // ok: vygl.java.spring.command-injection
        return new ProcessBuilder("/bin/ls", "-alh").start();
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Process pingUnannotatedHelper(String host) throws Exception {
        // ok: vygl.java.spring.command-injection
        return Runtime.getRuntime().exec("ping -c 1 " + host);
    }

    // A bound request body object: its fields are request data.
    @PostMapping("/job")
    public Process job(@RequestBody JobRequest body) throws Exception {
        // ruleid: vygl.java.spring.command-injection
        return new ProcessBuilder("sh", "-c", body.getCommand()).start();
    }

    // A multi-valued request parameter.
    @GetMapping("/argv")
    public Process argv(@RequestParam java.util.List<String> args) throws Exception {
        // ruleid: vygl.java.spring.command-injection
        return new ProcessBuilder(args).start();
    }

    // A numeric path / query value cannot carry a command.
    @GetMapping("/nice/{level}")
    public Process nice(@PathVariable int level, @RequestParam Long pid) throws Exception {
        // ok: vygl.java.spring.command-injection
        return new ProcessBuilder("renice", String.valueOf(level), String.valueOf(pid)).start();
    }
}
