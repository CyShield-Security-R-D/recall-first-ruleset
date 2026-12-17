package printing.queue;

import java.io.IOException;
import org.springframework.web.bind.annotation.*;

@RestController
public class PrintJobController {

    @PostMapping("/jobs/cancel")
    public void cancelJob(javax.servlet.http.HttpServletRequest cancelRequest) throws IOException {
        String jobId = cancelRequest.getParameter("job");
        // ruleid: vygl.java.inject.commandinjection
        Runtime.getRuntime().exec("lprm " + jobId);
    }

    @GetMapping("/printers/{printer}/status")
    public Process printerStatus(@PathVariable("printer") String printer) throws IOException {
        // ruleid: vygl.java.inject.commandinjection
        ProcessBuilder status = new ProcessBuilder("sh", "-c", "lpstat -p " + printer);
        // ruleid: vygl.java.inject.commandinjection
        return status.start();
    }

    @PostMapping("/jobs/convert")
    public void convert(@RequestParam("file") String sourceFile) throws IOException {
        // ruleid: vygl.java.inject.commandinjection
        org.apache.commons.exec.CommandLine.parse("gs -sDEVICE=pdfwrite " + sourceFile);
    }

    @GetMapping("/queue")
    public Process listQueue() throws IOException {
        // todook: vygl.java.inject.commandinjection
        return Runtime.getRuntime().exec("lpq -a");
    }

    @PostMapping("/queue/purge")
    public Process purgeQueue() throws IOException {
        // ok: vygl.java.inject.commandinjection
        ProcessBuilder purge = new ProcessBuilder("lprm", "-");
        // todook: vygl.java.inject.commandinjection
        return purge.start();
    }

    @PostMapping("/queue/copies")
    public void setCopies(@RequestParam("copies") int copies) throws IOException {
        // todook: vygl.java.inject.commandinjection
        Runtime.getRuntime().exec(new String[] {"lpoptions", "-o", "copies=" + copies});
    }
}
