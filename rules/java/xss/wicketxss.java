package fixtures.guestbook;

import org.apache.wicket.Component;
import org.apache.wicket.markup.html.basic.Label;

public class GuestbookPage extends org.apache.wicket.markup.html.WebPage {

    public GuestbookPage(String visitorName, String visitorMessage) {
        // Visitor text rendered as raw markup.
        Label nameLabel = new Label("visitorName", visitorName);
        // ruleid: vygl.java.xss.wicketxss
        nameLabel.setEscapeModelStrings(false);
        add(nameLabel);

        Label body = new org.apache.wicket.markup.html.basic.MultiLineLabel("visitorMessage", visitorMessage);
        // ruleid: vygl.java.xss.wicketxss
        body.setEscapeModelStrings(false);
        add(body);

        // Escaping left on explicitly.
        Label footer = new Label("signedBy", visitorName);
        // ok: vygl.java.xss.wicketxss
        footer.setEscapeModelStrings(true);
        add(footer);

        // Other rendering switches are unrelated to output encoding.
        Component counter = new Label("entryCount", "42");
        // ok: vygl.java.xss.wicketxss
        counter.setRenderBodyOnly(false);
        // ok: vygl.java.xss.wicketxss
        counter.setOutputMarkupId(true);
        add(counter);
    }
}
