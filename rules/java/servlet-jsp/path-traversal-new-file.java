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
}
