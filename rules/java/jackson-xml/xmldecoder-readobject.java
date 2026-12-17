package jacksonxml;

import java.beans.XMLDecoder;
import java.io.InputStream;
import javax.xml.bind.JAXBContext;
import javax.xml.bind.Unmarshaller;

public class XmldecoderReadobject {

    public Object decode(InputStream in) {
        XMLDecoder decoder = new XMLDecoder(in);
        // ruleid: vygl.java.jackson-xml.xmldecoder-readobject
        return decoder.readObject();
    }

    public Object safeBind(InputStream in) throws Exception {
        JAXBContext ctx = JAXBContext.newInstance(Order.class);
        Unmarshaller unmarshaller = ctx.createUnmarshaller();
        // ok: vygl.java.jackson-xml.xmldecoder-readobject
        return unmarshaller.unmarshal(in);
    }

    static class Order {
        public int id;
    }
}
