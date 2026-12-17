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
}
