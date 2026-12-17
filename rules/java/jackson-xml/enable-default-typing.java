package jacksonxml;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.fasterxml.jackson.databind.jsontype.BasicPolymorphicTypeValidator;
import com.fasterxml.jackson.databind.jsontype.PolymorphicTypeValidator;
import com.fasterxml.jackson.databind.jsontype.impl.LaissezFaireSubTypeValidator;
import com.fasterxml.jackson.dataformat.xml.XmlMapper;

public class EnableDefaultTyping {

    public Object legacyDefaultTyping(String xml) throws Exception {
        XmlMapper mapper = new XmlMapper();
        // ruleid: vygl.java.jackson-xml.enable-default-typing
        mapper.enableDefaultTyping();
        return mapper.readValue(xml, Object.class);
    }

    public Object laissezFaire(String xml) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: vygl.java.jackson-xml.enable-default-typing
        mapper.activateDefaultTyping(LaissezFaireSubTypeValidator.instance);
        return mapper.readValue(xml, Object.class);
    }

    public Object laissezFaireWithDefaulting(String xml) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: vygl.java.jackson-xml.enable-default-typing
        mapper.activateDefaultTyping(LaissezFaireSubTypeValidator.instance, ObjectMapper.DefaultTyping.NON_FINAL);
        return mapper.readValue(xml, Object.class);
    }

    public Object enableAsProperty(String xml) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: vygl.java.jackson-xml.enable-default-typing
        mapper.activateDefaultTypingAsProperty(LaissezFaireSubTypeValidator.instance, ObjectMapper.DefaultTyping.NON_FINAL, "@class");
        return mapper.readValue(xml, Object.class);
    }

    public Object legacyEnableAsProperty(String xml) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ruleid: vygl.java.jackson-xml.enable-default-typing
        mapper.enableDefaultTypingAsProperty(ObjectMapper.DefaultTyping.NON_FINAL, "@class");
        return mapper.readValue(xml, Object.class);
    }

    public Object restrictedTyping(String xml) throws Exception {
        XmlMapper mapper = new XmlMapper();
        PolymorphicTypeValidator ptv = BasicPolymorphicTypeValidator.builder()
                .allowIfBaseType(com.example.SafeBase.class)
                .build();
        // ok: vygl.java.jackson-xml.enable-default-typing
        mapper.activateDefaultTyping(ptv);
        return mapper.readValue(xml, Object.class);
    }

    public Object restrictedTypingInline(String xml) throws Exception {
        ObjectMapper mapper = new ObjectMapper();
        // ok: vygl.java.jackson-xml.enable-default-typing
        mapper.activateDefaultTyping(BasicPolymorphicTypeValidator.builder()
                .allowIfBaseType(com.example.SafeBase.class)
                .build());
        return mapper.readValue(xml, Object.class);
    }

    public Object noDefaultTyping(String xml) throws Exception {
        XmlMapper mapper = new XmlMapper();
        // ok: vygl.java.jackson-xml.enable-default-typing
        return mapper.readValue(xml, com.example.SafeBase.class);
    }
}
