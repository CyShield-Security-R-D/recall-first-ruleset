package spring;

import org.springframework.core.serializer.support.DeserializingConverter;
import org.springframework.core.serializer.DefaultDeserializer;
import org.springframework.data.redis.serializer.JdkSerializationRedisSerializer;

public class InsecureDeserializer {

    private final DeserializingConverter converter = new DeserializingConverter();
    private final DefaultDeserializer defaultDeserializer = new DefaultDeserializer();
    private final JdkSerializationRedisSerializer redisSerializer = new JdkSerializationRedisSerializer();

    public Object viaConverterField(byte[] bytes) {
        // ruleid: vygl.java.spring.insecure-deserializer
        return converter.convert(bytes);
    }

    public Object viaConverterInline(byte[] bytes) {
        // ruleid: vygl.java.spring.insecure-deserializer
        return new DeserializingConverter().convert(bytes);
    }

    public Object viaDefaultDeserializerField(java.io.InputStream in) throws Exception {
        // ruleid: vygl.java.spring.insecure-deserializer
        return defaultDeserializer.deserialize(in);
    }

    public Object viaDefaultDeserializerInline(java.io.InputStream in) throws Exception {
        // ruleid: vygl.java.spring.insecure-deserializer
        return new DefaultDeserializer().deserialize(in);
    }

    public Object viaRedisField(byte[] bytes) {
        // ruleid: vygl.java.spring.insecure-deserializer
        return redisSerializer.deserialize(bytes);
    }

    public Object viaRedisInline(byte[] bytes) {
        // ruleid: vygl.java.spring.insecure-deserializer
        return new JdkSerializationRedisSerializer().deserialize(bytes);
    }

    // A type-safe JSON serializer is not native deserialization.
    public Object safeJson(byte[] bytes,
            org.springframework.data.redis.serializer.Jackson2JsonRedisSerializer<Object> json) {
        // ok: vygl.java.spring.insecure-deserializer
        return json.deserialize(bytes);
    }
}
