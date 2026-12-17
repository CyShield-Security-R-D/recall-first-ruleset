package jacksonxml;

import javax.xml.XMLConstants;
import javax.xml.transform.Source;
import javax.xml.validation.Schema;
import javax.xml.validation.SchemaFactory;

public class SchemafactoryXxe {

    public Schema compileUnsafe(Source schemaSource) throws Exception {
        SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
        // ruleid: vygl.java.jackson-xml.schemafactory-xxe
        return factory.newSchema(schemaSource);
    }

    public Schema compileSafe(Source schemaSource) throws Exception {
        SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
        factory.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        factory.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
        // ok: vygl.java.jackson-xml.schemafactory-xxe
        return factory.newSchema(schemaSource);
    }

    public Schema compileChained(Source schemaSource) throws Exception {
        // ruleid: vygl.java.jackson-xml.schemafactory-xxe
        return SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI).newSchema(schemaSource);
    }

    public Schema compileSafeStoredThenUsed(Source schemaSource) throws Exception {
        SchemaFactory factory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
        factory.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        Schema schema = factory.newSchema(schemaSource);
        // ok: vygl.java.jackson-xml.schemafactory-xxe
        return schema;
    }
}
