package fixtures.newsletter;

import freemarker.template.Configuration;
import java.util.Map;
import org.apache.velocity.app.Velocity;

public class CampaignRenderer {

    private final Configuration freemarkerCfg;

    public CampaignRenderer(Configuration freemarkerCfg) {
        this.freemarkerCfg = freemarkerCfg;
    }

    // Marketing staff type the template body themselves; it is evaluated as Velocity source.
    public String renderDraft(String draftBody, org.apache.velocity.VelocityContext vars) {
        java.io.StringWriter page = new java.io.StringWriter();
        // ruleid: vygl.java.templateinjection.templateinjection
        Velocity.evaluate(vars, page, "draft", draftBody);
        return page.toString();
    }

    // Template chosen by name from the request.
    public String renderNamed(String requestedName, Map<String, Object> model) throws Exception {
        java.io.StringWriter page = new java.io.StringWriter();
        freemarker.template.Template chosen = freemarkerCfg.getTemplate(requestedName);
        // ruleid: vygl.java.templateinjection.templateinjection
        chosen.process(model, page);
        return page.toString();
    }

    // Template source is a compile-time constant.
    public String renderGreeting(org.apache.velocity.VelocityContext vars) {
        java.io.StringWriter page = new java.io.StringWriter();
        // ok: vygl.java.templateinjection.templateinjection
        Velocity.evaluate(vars, page, "greeting", "Hello $subscriber.firstName!");
        return page.toString();
    }

    // Fixed template file, only the data model varies.
    public String renderWelcome(Map<String, Object> model) throws Exception {
        java.io.StringWriter page = new java.io.StringWriter();
        freemarker.template.Template welcome = freemarkerCfg.getTemplate("welcome.ftl");
        // ok: vygl.java.templateinjection.templateinjection
        welcome.process(model, page);
        return page.toString();
    }
}
