package reports.export;

import java.io.IOException;
import org.apache.commons.io.FilenameUtils;

public class ReportArchive {

    private final String exportDir = "/var/lib/reports/export";

    java.io.InputStream openByName(String reportName) throws IOException {
        // ruleid: vygl.java.file.tainted-file-path
        return new java.io.FileInputStream(exportDir + reportName);
    }

    java.io.File locate(String tenantFolder, String reportName) {
        // ruleid: vygl.java.file.tainted-file-path
        java.io.File wanted = new java.io.File(tenantFolder, reportName);
        return wanted;
    }

    java.nio.file.Path locateNio(String tenantFolder, String reportName) {
        // ruleid: vygl.java.file.tainted-file-path
        return java.nio.file.Paths.get(tenantFolder, reportName);
    }

    java.io.Writer openIndex(String tenantFolder) throws IOException {
        // ok: vygl.java.file.tainted-file-path
        return new java.io.FileWriter(tenantFolder + "/index.csv");
    }

    java.io.File manifest(String tenantFolder) {
        // ok: vygl.java.file.tainted-file-path
        return new java.io.File(tenantFolder, "manifest.json");
    }

    java.io.File locateByLeafName(String reportName) {
        String leaf = FilenameUtils.getName(reportName);
        // ok: vygl.java.file.tainted-file-path
        return new java.io.File(exportDir, leaf);
    }

    java.io.File locateContained(String reportName) throws IOException {
        // todook: vygl.java.file.tainted-file-path
        java.io.File wanted = new java.io.File(exportDir, reportName);
        if (!wanted.getCanonicalPath().startsWith(exportDir + java.io.File.separator)) {
            throw new SecurityException("report outside export directory");
        }
        return wanted;
    }

    java.io.File locateChecked(String reportName) {
        // todook: vygl.java.file.tainted-file-path
        java.io.File wanted = new java.io.File(exportDir, reportName);
        ensureWithinExportDir(wanted);
        return wanted;
    }

    private void ensureWithinExportDir(java.io.File candidate) {
        if (!candidate.toPath().normalize().startsWith(exportDir)) {
            throw new SecurityException("report outside export directory");
        }
    }
}
