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
}
