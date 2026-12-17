package xss;

import com.google.gwt.dom.client.Element;
import com.google.gwt.safehtml.shared.SafeHtmlUtils;
import com.google.gwt.user.client.Window;
import com.google.gwt.user.client.ui.HTML;
import com.google.gwt.user.client.ui.HTMLPanel;
import com.google.gwt.user.client.ui.Label;
import com.google.gwt.user.client.ui.TextBox;

public class GwtUnsafeHtml {

    public void innerHtmlSink(TextBox box, Element el) {
        String value = box.getText();
        // ruleid: vygl.java.xss.gwt-unsafe-html
        el.setInnerHTML("<div>" + value + "</div>");
    }

    public HTML htmlWidget() {
        String name = Window.Location.getParameter("name");
        // ruleid: vygl.java.xss.gwt-unsafe-html
        return new HTML("<h1>Hello " + name + "</h1>");
    }

    public HTMLPanel panel() {
        String name = Window.Location.getParameter("name");
        // ruleid: vygl.java.xss.gwt-unsafe-html
        return new HTMLPanel("<p>" + name + "</p>");
    }

    public void labelSetHtml(Label label) {
        String name = Window.Location.getParameter("name");
        // ruleid: vygl.java.xss.gwt-unsafe-html
        label.setHTML("<span>" + name + "</span>");
    }

    public void fromTrusted(TextBox box, Element el) {
        String value = box.getText();
        // ruleid: vygl.java.xss.gwt-unsafe-html
        el.setInnerHTML(SafeHtmlUtils.fromTrustedString(value).asString());
    }

    public HTML safeEscaped() {
        String name = Window.Location.getParameter("name");
        String safe = SafeHtmlUtils.htmlEscape(name);
        // ok: vygl.java.xss.gwt-unsafe-html
        return new HTML("<h1>Hello " + safe + "</h1>");
    }

    public HTML safeStatic() {
        // ok: vygl.java.xss.gwt-unsafe-html
        return new HTML("<h1>Welcome</h1>");
    }
}
