package jacksonxml;

import org.apache.commons.lang3.SerializationUtils;

public class CommonsSerializationutilsDeserialize {

    public Object fromBytes(byte[] bytes) {
        // ruleid: vygl.java.jackson-xml.commons-serializationutils-deserialize
        return SerializationUtils.deserialize(bytes);
    }

    public Object fromStream(java.io.InputStream in) {
        // ruleid: vygl.java.jackson-xml.commons-serializationutils-deserialize
        return SerializationUtils.deserialize(in);
    }

    public Object fullyQualified(byte[] bytes) {
        // ruleid: vygl.java.jackson-xml.commons-serializationutils-deserialize
        return org.apache.commons.lang3.SerializationUtils.deserialize(bytes);
    }

    public Object legacyLang(byte[] bytes) {
        // ruleid: vygl.java.jackson-xml.commons-serializationutils-deserialize
        return org.apache.commons.lang.SerializationUtils.deserialize(bytes);
    }

    // Cloning via serialization round-trip of an in-process object is not untrusted input,
    // and clone() is a different method that must not fire.
    public Object safeClone(java.io.Serializable obj) {
        // ok: vygl.java.jackson-xml.commons-serializationutils-deserialize
        return SerializationUtils.clone(obj);
    }
}
