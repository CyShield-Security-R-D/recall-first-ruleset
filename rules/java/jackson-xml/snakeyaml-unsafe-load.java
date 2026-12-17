package jacksonxml;

import org.yaml.snakeyaml.Yaml;
import org.yaml.snakeyaml.constructor.SafeConstructor;
import org.yaml.snakeyaml.LoaderOptions;

public class SnakeyamlUnsafeLoad {

    private final Yaml fieldYaml = new Yaml();

    public Object loadUnsafe(String input) {
        Yaml yaml = new Yaml();
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return yaml.load(input);
    }

    public Iterable<Object> loadAllUnsafe(String input) {
        Yaml yaml = new Yaml();
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return yaml.loadAll(input);
    }

    public Object loadAsUnsafe(String input) {
        Yaml yaml = new Yaml();
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return yaml.loadAs(input, Object.class);
    }

    public Object loadConstructorUnsafe(String input) {
        Yaml yaml = new Yaml(new org.yaml.snakeyaml.constructor.Constructor(new LoaderOptions()));
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return yaml.load(input);
    }

    // Yaml held as a field — the old pattern-inside form missed this.
    public Object loadFromField(String input) {
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return fieldYaml.load(input);
    }

    // Yaml passed in as a parameter — also missed before.
    public Object loadFromParam(Yaml yaml, String input) {
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return yaml.load(input);
    }

    // Constructed and used inline.
    public Object loadInline(String input) {
        // ruleid: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return new Yaml().load(input);
    }

    public Object loadSafe(String input) {
        Yaml yaml = new Yaml(new SafeConstructor(new LoaderOptions()));
        // ok: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return yaml.load(input);
    }

    public Object loadSafeInline(String input) {
        // ok: vygl.java.jackson-xml.snakeyaml-unsafe-load
        return new Yaml(new SafeConstructor(new LoaderOptions())).load(input);
    }
}
