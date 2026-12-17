package fixtures.reports;

import java.io.File;
import java.io.FileInputStream;
import java.util.List;
import javax.servlet.http.Cookie;
import javax.servlet.http.HttpServletRequest;
import org.springframework.web.bind.annotation.RequestParam;

public class InvoiceArchive {

    private static final String ARCHIVE_ROOT = "/srv/invoices";

    // Request parameter used verbatim as a file location.
    public long sizeOfRequested(HttpServletRequest httpReq) {
        String wanted = httpReq.getParameter("invoice");
        // ruleid: vygl.java.inject.spotbugspathtraversalabsolute
        File target = new File(wanted);
        return target.length();
    }

    // Cookie value glued onto the archive root, still attacker controlled.
    public int firstByte(Cookie lastSeen) throws Exception {
        String location = ARCHIVE_ROOT + "/" + lastSeen.getValue();
        // ruleid: vygl.java.inject.spotbugspathtraversalabsolute
        try (FileInputStream stream = new FileInputStream(location)) {
            return stream.read();
        }
    }

    // Spring handler argument flowing into the NIO API.
    public List<String> show(@RequestParam String docName) {
        // ruleid: vygl.java.inject.spotbugspathtraversalabsolute
        java.nio.file.Path resolved = java.nio.file.Paths.get(docName);
        return List.of(resolved.toString());
    }

    // Only the last path segment survives, so directories cannot be chosen.
    public boolean existsByBaseName(HttpServletRequest httpReq) {
        String leaf = org.apache.commons.io.FilenameUtils.getName(httpReq.getParameter("invoice"));
        // ok: vygl.java.inject.spotbugspathtraversalabsolute
        File target = new File(ARCHIVE_ROOT, leaf);
        return target.exists();
    }

    // Nothing from the outside world reaches the path here.
    public boolean templatePresent() {
        // ok: vygl.java.inject.spotbugspathtraversalabsolute
        return java.nio.file.Paths.get(ARCHIVE_ROOT, "template.pdf").toFile().canRead();
    }

    // Numeric identifier computed locally, used to build a fixed file name.
    public File yearlySummary(int year) {
        String name = "summary-" + year + ".csv";
        // ok: vygl.java.inject.spotbugspathtraversalabsolute
        return new File(ARCHIVE_ROOT, name);
    }
}
