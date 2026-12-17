package fixtures.settings;

import java.beans.XMLDecoder;
import javax.servlet.http.HttpServletRequest;

public class DashboardLayoutImporter {

    // XMLDecoder executes whatever method calls the document describes.
    public Object importFromBody(HttpServletRequest upload) throws Exception {
        // ruleid: vygl.java.xxe.xmldecoder-taint
        try (XMLDecoder reader = new XMLDecoder(upload.getInputStream())) {
            return reader.readObject();
        }
    }

    public Object importFromFormPart(javax.servlet.http.Part layoutFile) throws Exception {
        java.io.InputStream bytes = layoutFile.getInputStream();
        // ruleid: vygl.java.xxe.xmldecoder-taint
        XMLDecoder reader = new XMLDecoder(bytes);
        return reader.readObject();
    }

    public Object importFromDisk(String exportedPath) throws Exception {
        // ruleid: vygl.java.xxe.xmldecoder-taint
        XMLDecoder reader = new XMLDecoder(new java.io.FileInputStream(exportedPath), this);
        return reader.readObject();
    }

    // Writing a layout out is harmless; nothing is decoded.
    public byte[] exportLayout(Object layout) {
        java.io.ByteArrayOutputStream sink = new java.io.ByteArrayOutputStream();
        // ok: vygl.java.xxe.xmldecoder-taint
        try (java.beans.XMLEncoder writer = new java.beans.XMLEncoder(sink)) {
            writer.writeObject(layout);
        }
        return sink.toByteArray();
    }

    // Uploaded layouts go through a data-only JSON mapper instead.
    public Object importAsJson(HttpServletRequest upload, LayoutJsonMapper mapper) throws Exception {
        // ok: vygl.java.xxe.xmldecoder-taint
        return mapper.readLayout(upload.getInputStream());
    }

    interface LayoutJsonMapper { Object readLayout(java.io.InputStream json); }
}
