package jacksonxml;

import com.cedarsoftware.util.io.JsonReader;
import com.esotericsoftware.kryo.Kryo;
import com.esotericsoftware.kryo.io.Input;
import com.caucho.hessian.io.HessianInput;
import com.caucho.hessian.io.Hessian2Input;
import com.caucho.burlap.io.BurlapInput;
import org.exolab.castor.xml.Unmarshaller;
import flexjson.JSONDeserializer;
import com.owlike.genson.Genson;
import jodd.json.JsonParser;
import com.esotericsoftware.yamlbeans.YamlReader;

public class UnsafeDeserializerLibs {

    public Object jsonIoStatic(String json) {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return JsonReader.jsonToJava(json);
    }

    public Object jsonIoInstance(java.io.InputStream in) throws Exception {
        JsonReader reader = new JsonReader(in);
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return reader.readObject();
    }

    public Object kryoReadClassAndObject(Kryo kryo, Input in) {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return kryo.readClassAndObject(in);
    }

    public Object kryoReadObject(Kryo kryo, Input in) {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return kryo.readObject(in, Object.class);
    }

    public Object hessian(HessianInput in) throws Exception {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return in.readObject();
    }

    public Object hessian2(Hessian2Input in) throws Exception {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return in.readObject();
    }

    public Object burlap(BurlapInput in) throws Exception {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return in.readObject();
    }

    public Object castorStatic(java.io.Reader r) throws Exception {
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return Unmarshaller.unmarshal(Object.class, r);
    }

    public Object flexjson(String json) {
        JSONDeserializer<Object> d = new JSONDeserializer<>();
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return d.deserialize(json);
    }

    public Object genson(String json) {
        Genson genson = new Genson();
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return genson.deserialize(json, Object.class);
    }

    public Object jodd(String json) {
        JsonParser parser = new JsonParser();
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return parser.parse(json, Object.class);
    }

    public Object yamlbeans(java.io.Reader r) throws Exception {
        YamlReader reader = new YamlReader(r);
        // ruleid: vygl.java.jackson-xml.unsafe-deserializer-libs
        return reader.read();
    }

    // A plain Jackson POJO read with no polymorphism is safe and must not fire here.
    public Object safeJackson(String json,
            com.fasterxml.jackson.databind.ObjectMapper mapper) throws Exception {
        // ok: vygl.java.jackson-xml.unsafe-deserializer-libs
        return mapper.readValue(json, Order.class);
    }

    static class Order {
        public int id;
    }
}
