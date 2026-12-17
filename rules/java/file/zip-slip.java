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

    // ---- path containment guards (shared cases) ----
    static void containedNormalizedPath(java.nio.file.Path base, java.util.zip.ZipEntry e) throws java.io.IOException {
        java.nio.file.Path p = base.resolve(e.getName()).toAbsolutePath().normalize();
        if (!p.startsWith(base)) {
            throw new java.io.IOException("outside base");
        }
        // ok: vygl.java.file.zip-slip
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void containedCanonicalString(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // todook: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getCanonicalPath() + java.io.File.separator))
            throw new java.io.IOException("outside base");
        // ok: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void containedNormalizedChain(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // todook: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            return;
        }
        // ok: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void containedByNamedValidator(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // todook: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        ensureWithinBase(base, f);
        // ok: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void rawPrefixTestIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
    }

    static void canonicalPrefixWithoutSeparatorIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        String canonical = f.getCanonicalPath();
        if (!canonical.startsWith(base.getCanonicalPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(canonical).close();
    }

    static void guardWithoutExitIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            System.err.println("suspicious path");
        }
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void existenceCheckIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        checkPathExists(f);
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void normalisedBaseIsNotNormalisedResult(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // the base is normalised, the resolved result is not: startsWith passes for base/../../x
        java.nio.file.Path p = base.toPath().toAbsolutePath().normalize().resolve(name);
        if (!p.startsWith(base.toPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void canonicalBaseConcatIsNotCanonicalResult(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        String s = base.getCanonicalPath() + java.io.File.separator + name;
        if (!s.startsWith(base.getCanonicalPath() + java.io.File.separator)) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(s).close();
    }

    static void bareCheckPathIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        checkPath(f);
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void prefixNotEndingInSeparatorIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getParent() + base.getName())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void sameFileValidatorWithRawPrefixTestIsNotContainment(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // ruleid: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        requireUploadPrefix(f, name);
        // ruleid: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void containedBySameFileValidatorBody(java.io.File base, java.util.zip.ZipEntry e) throws java.io.IOException {
        String name = e.getName();
        // todook: vygl.java.file.zip-slip
        java.io.File f = new java.io.File(base, name);
        vetTarget(base, f);
        // ok: vygl.java.file.zip-slip
        new java.io.FileOutputStream(f).close();
    }

    static void checkPath(java.io.File f) throws java.io.IOException { }

    static void requireUploadPrefix(java.io.File f, String name) throws java.io.IOException {
        // Normalising something else does not turn a raw-string prefix test into a containment check.
        java.nio.file.Path parent = f.getAbsoluteFile().getParentFile().toPath().normalize();
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
    }

    static void vetTarget(java.io.File base, java.io.File f) throws java.io.IOException {
        try {
            java.nio.file.Path target = f.toPath().toAbsolutePath().normalize();
            if (!target.startsWith(base.toPath().toRealPath())) {
                throw new java.io.IOException("outside base");
            }
        } catch (java.nio.file.NoSuchFileException e) {
            throw new java.io.IOException(e);
        }
    }

    static void ensureWithinBase(java.io.File base, java.io.File f) throws java.io.IOException { }

    static void checkPathExists(java.io.File f) throws java.io.IOException { }
}
