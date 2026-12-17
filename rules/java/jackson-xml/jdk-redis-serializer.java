package jacksonxml;

import org.springframework.data.redis.serializer.JdkSerializationRedisSerializer;
import org.springframework.data.redis.serializer.Jackson2JsonRedisSerializer;
import org.springframework.data.redis.serializer.RedisSerializer;

public class JdkRedisSerializer {

    public RedisSerializer<Object> unsafeSerializer() {
        // ruleid: vygl.java.jackson-xml.jdk-redis-serializer
        return new JdkSerializationRedisSerializer();
    }

    public RedisSerializer<Order> safeSerializer() {
        // ok: vygl.java.jackson-xml.jdk-redis-serializer
        return new Jackson2JsonRedisSerializer<>(Order.class);
    }

    static class Order {
        public int id;
    }
}
