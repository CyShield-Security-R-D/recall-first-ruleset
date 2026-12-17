package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import javax.servlet.http.HttpServletRequest;

public class MessageAction extends ActionSupport {

    public String lookupFromParam(HttpServletRequest req) {
        String key = req.getParameter("msgKey");
        // ruleid: vygl.java.struts.ognl-gettext-message-injection
        return getText(key);
    }

    public String lookupWithDefaultFromParam(HttpServletRequest req) {
        String fallback = req.getParameter("fallback");
        // ruleid: vygl.java.struts.ognl-gettext-message-injection
        return getText("greeting.title", fallback);
    }

    public String safeStaticKey() {
        // ok: vygl.java.struts.ognl-gettext-message-injection
        return getText("greeting.title");
    }
}
