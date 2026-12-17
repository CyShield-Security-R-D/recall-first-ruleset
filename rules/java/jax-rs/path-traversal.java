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
}
