public class FileuploadFilenamePathTraversalAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.struts.fileupload-filename-path-traversal-audit
        new java.io.File(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.struts.fileupload-filename-path-traversal-audit
        new java.io.File("safe");
    }
}
