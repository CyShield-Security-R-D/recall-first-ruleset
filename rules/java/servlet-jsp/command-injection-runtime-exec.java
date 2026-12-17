import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import javax.servlet.ServletException;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.Part;

// Admin console of a self-hosted photo gallery: network checks, album backups and
// thumbnail generation are delegated to command-line tools.
public class GalleryMaintenanceServlet extends HttpServlet {

    private static final Map<String, String> PROBE_TARGETS = Map.of(
            "storage", "storage.example.test",
            "mirror", "mirror.example.test");

    @Override
    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws ServletException, IOException {
        String mirrorHost = request.getParameter("host");
        // ruleid: vygl.java.servlet-jsp.command-injection-runtime-exec
        Process probe = Runtime.getRuntime().exec("ping -c 2 " + mirrorHost);
        response.getWriter().println("probe started: " + probe.pid());
    }

    void backupAlbum(HttpServletRequest request) throws IOException {
        String albumLabel = request.getHeader("X-Album-Label");
        List<String> tarCommand = new ArrayList<>();
        tarCommand.add("tar");
        tarCommand.add("-czf");
        tarCommand.add("/var/backups/gallery/" + albumLabel + ".tgz");
        tarCommand.add("/srv/gallery/albums");
        // ruleid: vygl.java.servlet-jsp.command-injection-runtime-exec
        ProcessBuilder archiver = new ProcessBuilder(tarCommand);
        archiver.redirectErrorStream(true);
    }

    void makeThumbnail(HttpServletRequest request) throws IOException, ServletException {
        Part upload = request.getPart("photo");
        String uploadedName = upload.getSubmittedFileName();
        String resize = String.format("convert /srv/incoming/%s -thumbnail 240x240 /srv/thumbs/latest.jpg", uploadedName);
        // ruleid: vygl.java.servlet-jsp.command-injection-runtime-exec
        new ProcessBuilder("sh", "-c", resize).inheritIO();
    }

    void exportMetadata(jakarta.servlet.http.HttpServletRequest request) throws IOException {
        String format = request.getParameter("format");
        ProcessBuilder exporter = new ProcessBuilder();
        // ruleid: vygl.java.servlet-jsp.command-injection-runtime-exec
        exporter.command("/opt/gallery/bin/export-exif", "--format", format);
    }

    void diskUsage(HttpServletRequest request, HttpServletResponse response) throws IOException {
        String requestedBy = request.getRemoteUser();
        log("disk usage requested by " + requestedBy);
        // ok: vygl.java.servlet-jsp.command-injection-runtime-exec
        Process usage = Runtime.getRuntime().exec(new String[] {"df", "-h", "/srv/gallery"});
        response.getWriter().println("df started: " + usage.pid());
    }

    void rotateLogs(HttpServletRequest request) throws IOException {
        String note = request.getParameter("note");
        log("log rotation requested: " + note);
        String logDir = getServletContext().getInitParameter("galleryLogDir");
        // ok: vygl.java.servlet-jsp.command-injection-runtime-exec
        new ProcessBuilder("/usr/sbin/logrotate", "-f", logDir + "/gallery.conf").start();
    }

    // The value that reaches the command is looked up in a fixed allow-list, exactly what the
    // message recommends, but the rule has no sanitizers so the lookup result stays tainted.
    void probeKnownTarget(HttpServletRequest request) throws IOException {
        String targetKey = request.getParameter("target");
        String knownHost = PROBE_TARGETS.getOrDefault(targetKey, "storage.example.test");
        // todook: vygl.java.servlet-jsp.command-injection-runtime-exec
        Runtime.getRuntime().exec(new String[] {"ping", "-c", "1", knownHost});
    }
}
