package jacksonxml;

import com.thoughtworks.xstream.XStream;
import com.thoughtworks.xstream.security.NoTypePermission;
import java.io.InputStream;
import java.io.Reader;

public class XstreamFromxml {

    public Object fromString(String xml) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return xstream.fromXML(xml);
    }

    public Object fromStream(InputStream in) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return xstream.fromXML(in);
    }

    public Object fromReader(Reader r) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return xstream.fromXML(r);
    }

    public Object viaUnmarshal(String xml) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return xstream.unmarshal(xstream.getHierarchicalStreamDriver().createReader(new java.io.StringReader(xml)));
    }

    public Object fromInline(String xml) {
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return new XStream().fromXML(xml);
    }

    public Object fromFile(java.io.File f) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return xstream.fromXML(f);
    }

    public Object fromUrl(java.net.URL u) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jackson-xml.xstream-fromxml
        return xstream.fromXML(u);
    }

    public Object lockedDown(String xml) {
        XStream xstream = new XStream();
        xstream.addPermission(NoTypePermission.NONE);
        xstream.allowTypes(new Class[]{Order.class});
        // ok: vygl.java.jackson-xml.xstream-fromxml
        return xstream.fromXML(xml);
    }

    static class Order {
        public int id;
    }
}
