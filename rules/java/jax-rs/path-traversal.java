package jaxrs;

import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.RandomAccessFile;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import javax.ws.rs.GET;
import javax.ws.rs.PathParam;
import javax.ws.rs.QueryParam;
import javax.ws.rs.HeaderParam;
import org.apache.commons.io.FileUtils;

@javax.ws.rs.Path("/files")
public class PathTraversal {

    private static final File BASE = new File("/var/data");

    @GET
    public File download(@QueryParam("name") String name) throws Exception {
        // ruleid: vygl.java.jax-rs.path-traversal
        FileInputStream fis = new FileInputStream(name);
        // ruleid: vygl.java.jax-rs.path-traversal
        FileReader fr = new FileReader(name);
        // ruleid: vygl.java.jax-rs.path-traversal
        RandomAccessFile raf = new RandomAccessFile(name, "r");
        // ruleid: vygl.java.jax-rs.path-traversal
        FileOutputStream fos = new FileOutputStream("/var/data/" + name);
        fis.close();
        // ruleid: vygl.java.jax-rs.path-traversal
        return new File("/var/data/" + name);
    }

    @GET
    @javax.ws.rs.Path("/read/{file}")
    public byte[] read(@PathParam("file") String file) throws Exception {
        // ruleid: vygl.java.jax-rs.path-traversal
        byte[] b = Files.readAllBytes(Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        java.util.List<String> l = Files.readAllLines(Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        String s = Files.readString(Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.lines(Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.newBufferedReader(Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.newInputStream(Paths.get(file));
        return b;
    }

    @GET
    @javax.ws.rs.Path("/write/{file}")
    public void write(@PathParam("file") String file, byte[] data) throws Exception {
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.write(Paths.get(file), data);
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.writeString(Paths.get(file), "x");
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.copy(Paths.get("/tmp/a"), Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.move(Paths.get("/tmp/a"), Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.delete(Paths.get(file));
        // ruleid: vygl.java.jax-rs.path-traversal
        Files.newOutputStream(Paths.get(file));
    }

    @GET
    @javax.ws.rs.Path("/nio")
    public byte[] nio(@QueryParam("path") String path) throws Exception {
        // ruleid: vygl.java.jax-rs.path-traversal
        Path p = Paths.get("/uploads", path);
        // ruleid: vygl.java.jax-rs.path-traversal
        Path p2 = Path.of(path);
        // ruleid: vygl.java.jax-rs.path-traversal
        return Files.readAllBytes(Paths.get("/uploads", path));
    }

    @GET
    @javax.ws.rs.Path("/lib")
    public String lib(@HeaderParam("X-File") String name) throws Exception {
        // ruleid: vygl.java.jax-rs.path-traversal
        String s = FileUtils.readFileToString(new File(name), "UTF-8");
        // ruleid: vygl.java.jax-rs.path-traversal
        com.google.common.io.Files.toByteArray(new File(name));
        return s;
    }

    @GET
    @javax.ws.rs.Path("/base")
    public File base(@QueryParam("name") String name) {
        // ruleid: vygl.java.jax-rs.path-traversal
        return new File(BASE, name);
    }

    @GET
    @javax.ws.rs.Path("/safe-allowlist")
    public File safeAllowlist(@QueryParam("name") String name) {
        String resolved;
        switch (name) {
            case "report":
                resolved = "/var/data/report.pdf";
                break;
            case "logo":
                resolved = "/var/data/logo.png";
                break;
            default:
                resolved = "/var/data/index.html";
        }
        // ok: vygl.java.jax-rs.path-traversal
        return new File(resolved);
    }

    @GET
    @javax.ws.rs.Path("/safe-const")
    public File safeConst() {
        // ok: vygl.java.jax-rs.path-traversal
        return new File("/var/data/index.html");
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private File downloadUnannotatedHelper(String name) throws Exception {
        // ok: vygl.java.jax-rs.path-traversal
        FileInputStream fis = new FileInputStream(name);
        // ok: vygl.java.jax-rs.path-traversal
        FileReader fr = new FileReader(name);
        // ok: vygl.java.jax-rs.path-traversal
        RandomAccessFile raf = new RandomAccessFile(name, "r");
        // ok: vygl.java.jax-rs.path-traversal
        FileOutputStream fos = new FileOutputStream("/var/data/" + name);
        fis.close();
        // ok: vygl.java.jax-rs.path-traversal
        return new File("/var/data/" + name);
    }

    // ---- path containment guards (shared cases) ----
    static void containedNormalizedPath(java.nio.file.Path base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        java.nio.file.Path p = base.resolve(raw).toAbsolutePath().normalize();
        if (!p.startsWith(base)) {
            throw new java.io.IOException("outside base");
        }
        // ok: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void containedCanonicalString(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getCanonicalPath() + java.io.File.separator))
            throw new java.io.IOException("outside base");
        // ok: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedNormalizedChain(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            return;
        }
        // ok: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedByNamedValidator(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        ensureWithinBase(base, f);
        // ok: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void rawPrefixTestIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
    }

    static void canonicalPrefixWithoutSeparatorIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        String canonical = f.getCanonicalPath();
        if (!canonical.startsWith(base.getCanonicalPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(canonical).close();
    }

    static void guardWithoutExitIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            System.err.println("suspicious path");
        }
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void existenceCheckIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        checkPathExists(f);
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void normalisedBaseIsNotNormalisedResult(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // the base is normalised, the resolved result is not: startsWith passes for base/../../x
        java.nio.file.Path p = base.toPath().toAbsolutePath().normalize().resolve(name);
        if (!p.startsWith(base.toPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void canonicalBaseConcatIsNotCanonicalResult(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        String s = base.getCanonicalPath() + java.io.File.separator + name;
        if (!s.startsWith(base.getCanonicalPath() + java.io.File.separator)) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(s).close();
    }

    static void bareCheckPathIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        checkPath(f);
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void prefixNotEndingInSeparatorIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getParent() + base.getName())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void sameFileValidatorWithRawPrefixTestIsNotContainment(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        requireUploadPrefix(f, name);
        // ruleid: vygl.java.jax-rs.path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedBySameFileValidatorBody(java.io.File base, @javax.ws.rs.QueryParam("f") String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.jax-rs.path-traversal
        java.io.File f = new java.io.File(base, name);
        vetTarget(base, f);
        // ok: vygl.java.jax-rs.path-traversal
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
