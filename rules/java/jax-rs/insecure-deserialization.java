package jaxrs;

import java.io.ByteArrayInputStream;
import java.io.InputStream;
import java.io.ObjectInputStream;
import com.fasterxml.jackson.databind.ObjectMapper;
import com.thoughtworks.xstream.XStream;
import org.yaml.snakeyaml.Yaml;
import org.apache.commons.lang3.SerializationUtils;
import javax.ws.rs.Consumes;
import javax.ws.rs.POST;
import javax.ws.rs.GET;
import javax.ws.rs.Path;
import javax.ws.rs.QueryParam;
import javax.ws.rs.HeaderParam;

@Path("/deser")
public class InsecureDeserialization {

    @POST
    @Path("/load")
    @Consumes("application/octet-stream")
    public Object load(InputStream body) throws Exception {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        ObjectInputStream ois = new ObjectInputStream(body);
        return ois.readObject();
    }

    @POST
    @Path("/load-unshared")
    public Object loadUnshared(InputStream body) throws Exception {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        ObjectInputStream ois = new ObjectInputStream(body);
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return ois.readUnshared();
    }

    @POST
    @Path("/xstream")
    public Object xstream(InputStream body) {
        XStream xstream = new XStream();
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return xstream.fromXML(body);
    }

    @POST
    @Path("/yaml")
    public Object yaml(String body) {
        Yaml yaml = new Yaml();
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return yaml.load(body);
    }

    @GET
    @Path("/fastjson")
    public Object fastjson(@QueryParam("p") String body) {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return com.alibaba.fastjson.JSON.parse(body);
    }

    @POST
    @Path("/commons")
    public Object commons(byte[] body) {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return SerializationUtils.deserialize(body);
    }

    @GET
    @Path("/header-blob")
    public Object headerBlob(@HeaderParam("X-Blob") String body) throws Exception {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        ObjectInputStream ois = new ObjectInputStream(new ByteArrayInputStream(body.getBytes()));
        return ois.readObject();
    }

    @POST
    @Path("/xmldecoder")
    public Object xmldecoder(InputStream body) {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        java.beans.XMLDecoder decoder = new java.beans.XMLDecoder(body);
        return decoder.readObject();
    }

    @POST
    @Path("/json-io")
    public Object jsonIo(String body) {
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return com.cedarsoftware.util.io.JsonReader.jsonToJava(body);
    }

    @POST
    @Path("/flexjson")
    public Object flexjson(String body) {
        flexjson.JSONDeserializer<Object> d = new flexjson.JSONDeserializer<>();
        // ruleid: vygl.java.jax-rs.insecure-deserialization
        return d.deserialize(body);
    }

    private final ObjectMapper mapper = new ObjectMapper();

    @POST
    @Path("/safe-json")
    @Consumes("application/json")
    public Object safeJson(InputStream body) throws Exception {
        // ok: vygl.java.jax-rs.insecure-deserialization
        return mapper.readValue(body, Dto.class);
    }

    public static class Dto {
        public String name;
    }

    // A private helper is not a resource method: its String parameter is not request data.
    private Object parseTrusted(String trusted) {
        Yaml yaml = new Yaml();
        // ok: vygl.java.jax-rs.insecure-deserialization
        return yaml.load(trusted);
    }

    @GET
    @Path("/local")
    public Object localVariable() {
        String fixed = "a: 1";
        Yaml yaml = new Yaml();
        // ok: vygl.java.jax-rs.insecure-deserialization
        return yaml.load(fixed);
    }

    // A stream that is not the entity parameter of a resource method (here: a helper that
    // restores a locally written cache file) is not request data.
    private Object restoreCache(InputStream cacheFile) throws Exception {
        // ok: vygl.java.jax-rs.insecure-deserialization
        ObjectInputStream ois = new ObjectInputStream(cacheFile);
        // ok: vygl.java.jax-rs.insecure-deserialization
        return ois.readObject();
    }

    // Not a handler parameter: a plain String argument of a private helper is not request data.
    private Object fastjsonUnannotatedHelper(String body) {
        // ok: vygl.java.jax-rs.insecure-deserialization
        return com.alibaba.fastjson.JSON.parse(body);
    }
}
