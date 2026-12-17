package jacksonxml;

import com.fasterxml.jackson.annotation.JsonSubTypes;
import com.fasterxml.jackson.annotation.JsonTypeInfo;

public class JsontypeinfoClassId {

    static class Envelope {
        // ruleid: vygl.java.jackson-xml.jsontypeinfo-class-id
        @JsonTypeInfo(use = JsonTypeInfo.Id.CLASS, include = JsonTypeInfo.As.PROPERTY)
        public Object payload;
    }

    static class MinimalEnvelope {
        // ruleid: vygl.java.jackson-xml.jsontypeinfo-class-id
        @JsonTypeInfo(use = JsonTypeInfo.Id.MINIMAL_CLASS, include = JsonTypeInfo.As.PROPERTY)
        public Object payload;
    }

    static class SafeEnvelope {
        // ok: vygl.java.jackson-xml.jsontypeinfo-class-id
        @JsonTypeInfo(use = JsonTypeInfo.Id.NAME, include = JsonTypeInfo.As.PROPERTY, property = "type")
        @JsonSubTypes({@JsonSubTypes.Type(value = Cat.class, name = "cat")})
        public Animal payload;
    }

    static class Animal {
    }

    static class Cat extends Animal {
    }
}
