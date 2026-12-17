package com.example.web;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.core.io.ResourceLoader;
import org.springframework.core.io.Resource;
import org.springframework.core.io.FileSystemResource;
import org.springframework.core.io.UrlResource;
import org.springframework.util.ResourceUtils;
import org.springframework.util.StringUtils;
import org.springframework.web.multipart.MultipartFile;
import org.apache.commons.io.FileUtils;
import javax.servlet.http.HttpServletRequest;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.RandomAccessFile;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

@RestController
class DownloadController {

    private static final File BASE = new File("/srv/files");
    private final ResourceLoader resourceLoader;

    DownloadController(ResourceLoader resourceLoader) {
        this.resourceLoader = resourceLoader;
    }

    @GetMapping("/download")
    public byte[] download(@RequestParam String name) throws IOException {
        // ruleid: vygl.java.spring.path-traversal-file
        FileInputStream fis = new FileInputStream(name);
        // ruleid: vygl.java.spring.path-traversal-file
        FileReader fr = new FileReader(name);
        // ruleid: vygl.java.spring.path-traversal-file
        RandomAccessFile raf = new RandomAccessFile(name, "r");
        // ruleid: vygl.java.spring.path-traversal-file
        File f = new File("/srv/files", name);
        return new byte[0];
    }

    @PostMapping("/upload")
    public void upload(@RequestParam String name) throws IOException {
        // ruleid: vygl.java.spring.path-traversal-file
        FileOutputStream fos = new FileOutputStream("/srv/out/" + name);
        // ruleid: vygl.java.spring.path-traversal-file
        FileWriter fw = new FileWriter("/srv/out/" + name);
        fos.close();
        fw.close();
    }

    @GetMapping("/nio/{file}")
    public byte[] nio(@PathVariable String file) throws IOException {
        // ruleid: vygl.java.spring.path-traversal-file
        Path p = Paths.get("/srv/files", file);
        // ruleid: vygl.java.spring.path-traversal-file
        Path p2 = Path.of(file);
        // ruleid: vygl.java.spring.path-traversal-file
        byte[] b = Files.readAllBytes(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        java.util.List<String> lines = Files.readAllLines(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        String s = Files.readString(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.newInputStream(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.newBufferedReader(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.lines(Paths.get(file));
        return b;
    }

    @PostMapping("/nio-write/{file}")
    public void nioWrite(@PathVariable String file, byte[] data) throws IOException {
        // ruleid: vygl.java.spring.path-traversal-file
        Files.write(Paths.get(file), data);
        // ruleid: vygl.java.spring.path-traversal-file
        Files.writeString(Paths.get(file), "x");
        // ruleid: vygl.java.spring.path-traversal-file
        Files.copy(Paths.get("/tmp/a"), Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.move(Paths.get("/tmp/a"), Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.delete(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.createDirectories(Paths.get(file));
        // ruleid: vygl.java.spring.path-traversal-file
        Files.newOutputStream(Paths.get(file));
    }

    @GetMapping("/resource")
    public Resource resource(@RequestParam String name) throws IOException {
        // ruleid: vygl.java.spring.path-traversal-file
        Resource r = resourceLoader.getResource(name);
        // ruleid: vygl.java.spring.path-traversal-file
        FileSystemResource fsr = new FileSystemResource(name);
        // ruleid: vygl.java.spring.path-traversal-file
        UrlResource ur = new UrlResource(name);
        // ruleid: vygl.java.spring.path-traversal-file
        File f = ResourceUtils.getFile(name);
        return r;
    }

    @GetMapping("/lib")
    public String lib(@RequestParam String name) throws IOException {
        // ruleid: vygl.java.spring.path-traversal-file
        String s = FileUtils.readFileToString(new File(name), "UTF-8");
        // ruleid: vygl.java.spring.path-traversal-file
        com.google.common.io.Files.toByteArray(new File(name));
        return s;
    }

    @GetMapping("/servlet")
    public byte[] servlet(HttpServletRequest req) throws IOException {
        String name = req.getParameter("file");
        // ruleid: vygl.java.spring.path-traversal-file
        return Files.readAllBytes(Paths.get("/srv", name));
    }

    @PostMapping("/multipart")
    public void multipart(MultipartFile mf) throws IOException {
        String name = mf.getOriginalFilename();
        // ruleid: vygl.java.spring.path-traversal-file
        FileOutputStream fos = new FileOutputStream("/srv/up/" + name);
        fos.close();
    }

    @GetMapping("/download-safe")
    public byte[] downloadSafe(@RequestParam String name) throws IOException {
        String clean = StringUtils.cleanPath(name);
        // ok: vygl.java.spring.path-traversal-file
        File f = new File(BASE, clean);
        return new byte[0];
    }

    @GetMapping("/download-const")
    public byte[] downloadConst() throws IOException {
        // ok: vygl.java.spring.path-traversal-file
        File f = new File("/srv/files/index.html");
        return new byte[0];
    }

    // ---- path containment guards (shared cases) ----
    static void containedNormalizedPath(java.nio.file.Path base, @RequestParam String raw) throws java.io.IOException {
        java.nio.file.Path p = base.resolve(raw).toAbsolutePath().normalize();
        if (!p.startsWith(base)) {
            throw new java.io.IOException("outside base");
        }
        // ok: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void containedCanonicalString(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getCanonicalPath() + java.io.File.separator))
            throw new java.io.IOException("outside base");
        // ok: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void containedNormalizedChain(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            return;
        }
        // ok: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void containedByNamedValidator(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        ensureWithinBase(base, f);
        // ok: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void rawPrefixTestIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        if (!name.startsWith("upload_")) {
            throw new java.io.IOException("bad name");
        }
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
    }

    static void canonicalPrefixWithoutSeparatorIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        String canonical = f.getCanonicalPath();
        if (!canonical.startsWith(base.getCanonicalPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(canonical).close();
    }

    static void guardWithoutExitIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        if (!f.toPath().normalize().startsWith(base.toPath())) {
            System.err.println("suspicious path");
        }
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void existenceCheckIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        checkPathExists(f);
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void normalisedBaseIsNotNormalisedResult(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // the base is normalised, the resolved result is not: startsWith passes for base/../../x
        java.nio.file.Path p = base.toPath().toAbsolutePath().normalize().resolve(name);
        if (!p.startsWith(base.toPath())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(p.toFile()).close();
    }

    static void canonicalBaseConcatIsNotCanonicalResult(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        String s = base.getCanonicalPath() + java.io.File.separator + name;
        if (!s.startsWith(base.getCanonicalPath() + java.io.File.separator)) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(s).close();
    }

    static void bareCheckPathIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        checkPath(f);
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void prefixNotEndingInSeparatorIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        if (!f.getCanonicalPath().startsWith(base.getParent() + base.getName())) {
            throw new java.io.IOException("outside base");
        }
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void sameFileValidatorWithRawPrefixTestIsNotContainment(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // ruleid: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        requireUploadPrefix(f, name);
        // ruleid: vygl.java.spring.path-traversal-file
        new java.io.FileOutputStream(f).close();
    }

    static void containedBySameFileValidatorBody(java.io.File base, @RequestParam String raw) throws java.io.IOException {
        String name = raw;
        // todook: vygl.java.spring.path-traversal-file
        java.io.File f = new java.io.File(base, name);
        vetTarget(base, f);
        // ok: vygl.java.spring.path-traversal-file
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
