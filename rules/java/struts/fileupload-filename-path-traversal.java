package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import java.io.File;
import java.io.FileOutputStream;
import java.io.FileWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.UUID;
import org.apache.commons.io.FilenameUtils;

public class UploadAction extends ActionSupport {

    private File upload;
    private String uploadFileName;
    private String uploadContentType;

    public String getUploadFileName() {
        return uploadFileName;
    }

    public void setUploadFileName(String uploadFileName) {
        this.uploadFileName = uploadFileName;
    }

    public void storeFromField() throws Exception {
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        Files.copy(upload.toPath(), Paths.get("/srv/www/uploads/" + getUploadFileName()));
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        Files.move(upload.toPath(), Paths.get("/srv/www/uploads/" + getUploadFileName()));
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        Files.write(Paths.get("/srv/www/uploads/" + getUploadFileName()), new byte[0]);
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        Files.writeString(Paths.get("/srv/www/uploads/" + getUploadFileName()), "x");
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        Files.newOutputStream(Paths.get("/srv/www/uploads/" + getUploadFileName()));
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        Files.newBufferedWriter(Paths.get("/srv/www/uploads/" + getUploadFileName()));
    }

    public void streamFromField() throws Exception {
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        FileOutputStream out = new FileOutputStream("/srv/www/uploads/" + getUploadFileName());
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        FileWriter fw = new FileWriter("/srv/www/uploads/" + getUploadFileName());
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        File dest = new File("/srv/www/uploads/", getUploadFileName());
        out.close();
    }

    public void partWrite(javax.servlet.http.Part part) throws Exception {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        part.write("/srv/www/uploads/" + name);
    }

    public void springTransfer(org.springframework.web.multipart.MultipartFile mf) throws Exception {
        String name = mf.getOriginalFilename();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        mf.transferTo(new File("/srv/www/uploads/", name));
    }

    public void safeServerName() throws Exception {
        String stored = UUID.randomUUID().toString() + ".dat";
        // ok: vygl.java.struts.fileupload-filename-path-traversal
        File dest = new File("/srv/www/uploads/", stored);
        Files.copy(upload.toPath(), dest.toPath());
    }

    public void safeSanitized() throws Exception {
        String clean = FilenameUtils.getName(getUploadFileName());
        // ok: vygl.java.struts.fileupload-filename-path-traversal
        File dest = new File("/srv/www/uploads/", clean);
        Files.copy(upload.toPath(), dest.toPath());
    }

    // ---- path containment guards (shared cases) ----
    static void containedNormalizedPath(java.nio.file.Path base, javax.servlet.http.Part part) throws java.io.IOException {
        java.nio.file.Path p = base.resolve(part.getSubmittedFileName()).toAbsolutePath().normalize();
        if (!p.startsWith(base)) {
            throw new java.io.IOException("outside base");
        }
        // ok: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void containedCanonicalString(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // todook: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getCanonicalPath() + java.io.File.separator))
            throw new java.io.IOException("outside base");
        // ok: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedNormalizedChain(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // todook: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            return;
        }
        // ok: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedByNamedValidator(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // todook: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        ensureWithinBase(base, f);
        // ok: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void rawPrefixTestIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
    }

    static void canonicalPrefixWithoutSeparatorIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        String canonical = f.getCanonicalPath();
        if (!canonical.startsWith(base.getCanonicalPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(canonical).close();
    }

    static void guardWithoutExitIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            System.err.println("suspicious path");
        }
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void existenceCheckIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        checkPathExists(f);
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void normalisedBaseIsNotNormalisedResult(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // the base is normalised, the resolved result is not: startsWith passes for base/../../x
        java.nio.file.Path p = base.toPath().toAbsolutePath().normalize().resolve(name);
        if (!p.startsWith(base.toPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void canonicalBaseConcatIsNotCanonicalResult(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        String s = base.getCanonicalPath() + java.io.File.separator + name;
        if (!s.startsWith(base.getCanonicalPath() + java.io.File.separator)) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(s).close();
    }

    static void bareCheckPathIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        checkPath(f);
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void prefixNotEndingInSeparatorIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getParent() + base.getName())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void sameFileValidatorWithRawPrefixTestIsNotContainment(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        requireUploadPrefix(f, name);
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal
        new java.io.FileOutputStream(f).close();
    }

    static void containedBySameFileValidatorBody(java.io.File base, javax.servlet.http.Part part) throws java.io.IOException {
        String name = part.getSubmittedFileName();
        // todook: vygl.java.struts.fileupload-filename-path-traversal
        java.io.File f = new java.io.File(base, name);
        vetTarget(base, f);
        // ok: vygl.java.struts.fileupload-filename-path-traversal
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
