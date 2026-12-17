package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.RandomAccessFile;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import javax.servlet.http.HttpServletRequest;
import org.apache.commons.io.FilenameUtils;

public class DownloadAction extends ActionSupport {

    private String fileName;

    public String getFileName() {
        return fileName;
    }

    public void setFileName(String fileName) {
        this.fileName = fileName;
    }

    public File openFromField() {
        // ruleid: vygl.java.struts.action-param-path-traversal
        return new File("/var/data/" + getFileName());
    }

    public void readFromRequest(HttpServletRequest req) throws Exception {
        String path = req.getParameter("path");
        // ruleid: vygl.java.struts.action-param-path-traversal
        FileInputStream fis = new FileInputStream(path);
        // ruleid: vygl.java.struts.action-param-path-traversal
        FileReader fr = new FileReader(path);
        // ruleid: vygl.java.struts.action-param-path-traversal
        RandomAccessFile raf = new RandomAccessFile(path, "r");
        // ruleid: vygl.java.struts.action-param-path-traversal
        FileOutputStream fos = new FileOutputStream(path);
        // ruleid: vygl.java.struts.action-param-path-traversal
        FileWriter fw = new FileWriter(path);
        fis.close();
    }

    public void nioFromRequest(HttpServletRequest req) throws Exception {
        String name = req.getParameter("name");
        // ruleid: vygl.java.struts.action-param-path-traversal
        Path p = Paths.get("/srv/uploads", name);
        // ruleid: vygl.java.struts.action-param-path-traversal
        Path p2 = Path.of(name);
        // ruleid: vygl.java.struts.action-param-path-traversal
        byte[] b = Files.readAllBytes(Paths.get(name));
        // ruleid: vygl.java.struts.action-param-path-traversal
        Files.readAllLines(Paths.get(name));
        // ruleid: vygl.java.struts.action-param-path-traversal
        Files.lines(Paths.get(name));
        // ruleid: vygl.java.struts.action-param-path-traversal
        Files.write(Paths.get(name), b);
        // ruleid: vygl.java.struts.action-param-path-traversal
        Files.copy(Paths.get("/tmp/a"), Paths.get(name));
        // ruleid: vygl.java.struts.action-param-path-traversal
        Files.newInputStream(Paths.get(name));
    }

    public File safeSanitized() {
        String clean = FilenameUtils.getName(getFileName());
        // ok: vygl.java.struts.action-param-path-traversal
        return new File("/var/data/", clean);
    }

    public File safeConst() {
        // ok: vygl.java.struts.action-param-path-traversal
        return new File("/var/data/index.html");
    }

    // ---- path containment guards (shared cases) ----
    static void containedNormalizedPath(java.nio.file.Path base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        java.nio.file.Path p = base.resolve(req.getParameter("f")).toAbsolutePath().normalize();
        if (!p.startsWith(base)) {
            throw new java.io.IOException("outside base");
        }
        // ok: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void containedCanonicalString(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getCanonicalPath() + java.io.File.separator))
            throw new java.io.IOException("outside base");
        // ok: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedNormalizedChain(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            return;
        }
        // ok: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedByNamedValidator(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        ensureWithinBase(base, f);
        // ok: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void rawPrefixTestIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
    }

    static void canonicalPrefixWithoutSeparatorIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        String canonical = f.getCanonicalPath();
        if (!canonical.startsWith(base.getCanonicalPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(canonical).close();
    }

    static void guardWithoutExitIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            System.err.println("suspicious path");
        }
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void existenceCheckIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        checkPathExists(f);
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void normalisedBaseIsNotNormalisedResult(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // the base is normalised, the resolved result is not: startsWith passes for base/../../x
        java.nio.file.Path p = base.toPath().toAbsolutePath().normalize().resolve(name);
        if (!p.startsWith(base.toPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void canonicalBaseConcatIsNotCanonicalResult(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        String s = base.getCanonicalPath() + java.io.File.separator + name;
        if (!s.startsWith(base.getCanonicalPath() + java.io.File.separator)) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(s).close();
    }

    static void bareCheckPathIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        checkPath(f);
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void prefixNotEndingInSeparatorIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getParent() + base.getName())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void sameFileValidatorWithRawPrefixTestIsNotContainment(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // ruleid: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        requireUploadPrefix(f, name);
        // ruleid: vygl.java.struts.action-param-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedBySameFileValidatorBody(java.io.File base, javax.servlet.http.HttpServletRequest req) throws java.io.IOException {
        String name = req.getParameter("f");
        // todook: vygl.java.struts.action-param-path-traversal
        java.io.File f = new java.io.File(base, name);
        vetTarget(base, f);
        // ok: vygl.java.struts.action-param-path-traversal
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
