package file;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;
import org.apache.commons.compress.archivers.tar.TarArchiveEntry;
import org.apache.commons.io.FilenameUtils;

public class ZipExtractor {

    public void extract(ZipInputStream zis, File destDir) throws IOException {
        ZipEntry entry;
        while ((entry = zis.getNextEntry()) != null) {
            String name = entry.getName();
            // ruleid: vygl.java.file.zip-slip
            File out = new File(destDir, name);
            // ruleid: vygl.java.file.zip-slip
            FileOutputStream fos = new FileOutputStream(new File(destDir, name));
            // ruleid: vygl.java.file.zip-slip
            Path p = Paths.get("/srv/unzip", name);
            // ruleid: vygl.java.file.zip-slip
            Files.copy(zis, Paths.get("/srv/unzip", name));
            // ruleid: vygl.java.file.zip-slip
            Files.write(Paths.get("/srv/unzip/" + name), new byte[0]);
            // ruleid: vygl.java.file.zip-slip
            Files.newOutputStream(Paths.get("/srv/unzip", name));
            fos.close();
        }
    }

    public void extractTar(TarArchiveEntry entry, InputStream in, File destDir) throws IOException {
        String name = entry.getName();
        // ruleid: vygl.java.file.zip-slip
        File out = new File(destDir, name);
        // ruleid: vygl.java.file.zip-slip
        Files.copy(in, out.toPath());
    }

    public void safeBasename(ZipEntry entry, File destDir) throws IOException {
        String name = FilenameUtils.getName(entry.getName());
        // ok: vygl.java.file.zip-slip
        File out = new File(destDir, name);
        out.createNewFile();
    }

    public void safeFixedName(File destDir) throws IOException {
        // ok: vygl.java.file.zip-slip
        File out = new File(destDir, "extracted.dat");
        out.createNewFile();
    }
}
