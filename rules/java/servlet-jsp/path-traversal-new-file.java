import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.RandomAccessFile;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.nio.file.Path;
import javax.servlet.ServletContext;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import org.apache.commons.io.FilenameUtils;

public class PathTraversalNewFile extends HttpServlet {

    private static final String BASE = "/var/app/uploads/";

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("file");

        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        File f = new File(BASE + name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        FileInputStream in = new FileInputStream(name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        FileReader fr = new FileReader(name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        RandomAccessFile raf = new RandomAccessFile(name, "r");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        FileOutputStream fos = new FileOutputStream(BASE + name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        FileWriter fw = new FileWriter(BASE + name);
        in.close();
    }

    protected void doNio(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getHeader("X-File");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        Path p = Paths.get(BASE, name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        Path p2 = Path.of(name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        byte[] b = Files.readAllBytes(Paths.get(name));
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.util.List<String> l = Files.readAllLines(Paths.get(name));
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        Files.newInputStream(Paths.get(name));
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        Files.lines(Paths.get(name));
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        Files.write(Paths.get(name), b);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        Files.copy(Paths.get("/tmp/a"), Paths.get(name));
    }

    protected void doPathInfo(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getPathInfo();
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        File f = new File(BASE + name);
        f.length();
    }

    protected void doResource(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = request.getParameter("res");
        ServletContext ctx = getServletContext();
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.InputStream is = ctx.getResourceAsStream(name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        String real = ctx.getRealPath(name);
        is.close();
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String name = FilenameUtils.getName(request.getParameter("file"));
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
        File f = new File(BASE + name);
        f.length();
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
        File f = new File(BASE + "default.txt");
        f.length();
    }

    // ---- path containment guards (shared cases) ----
    static void containedNormalizedPath(java.nio.file.Path base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        java.nio.file.Path p = base.resolve(req.getParameter("f")).toAbsolutePath().normalize();
        if (!p.startsWith(base)) {
            throw new java.io.IOException("outside base");
        }
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void containedCanonicalString(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getCanonicalPath() + java.io.File.separator))
            throw new java.io.IOException("outside base");
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void containedNormalizedChain(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            return;
        }
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void containedByNamedValidator(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        ensureWithinBase(base, f);
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void rawPrefixTestIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
    }

    static void canonicalPrefixWithoutSeparatorIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        String canonical = f.getCanonicalPath();
        if (!canonical.startsWith(base.getCanonicalPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(canonical).close();
    }

    static void guardWithoutExitIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            System.err.println("suspicious path");
        }
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void existenceCheckIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        checkPathExists(f);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void normalisedBaseIsNotNormalisedResult(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // the base is normalised, the resolved result is not: startsWith passes for base/../../x
        java.nio.file.Path p = base.toPath().toAbsolutePath().normalize().resolve(name);
        if (!p.startsWith(base.toPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void canonicalBaseConcatIsNotCanonicalResult(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        String s = base.getCanonicalPath() + java.io.File.separator + name;
        if (!s.startsWith(base.getCanonicalPath() + java.io.File.separator)) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(s).close();
    }

    static void bareCheckPathIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        checkPath(f);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void prefixNotEndingInSeparatorIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getParent() + base.getName())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void sameFileValidatorWithRawPrefixTestIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        requireUploadPrefix(f, name);
        // ruleid: vygl.java.servlet-jsp.path-traversal-new-file
        new java.io.FileOutputStream(f).close();
    }

    static void containedBySameFileValidatorBody(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.servlet-jsp.path-traversal-new-file
        java.io.File f = new java.io.File(base, name);
        vetTarget(base, f);
        // ok: vygl.java.servlet-jsp.path-traversal-new-file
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
