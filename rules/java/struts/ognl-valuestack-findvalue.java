package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import com.opensymphony.xwork2.util.ValueStack;
import com.opensymphony.xwork2.util.ValueStackFactory;
import javax.servlet.http.HttpServletRequest;

public class LookupAction extends ActionSupport {

    private ValueStack stack;

    public Object lookupFromParam(HttpServletRequest req) {
        String key = req.getParameter("key");
        // ruleid: vygl.java.struts.ognl-valuestack-findvalue
        return stack.findValue(key);
    }

    public String stringFromParam(HttpServletRequest req) {
        String expr = req.getParameter("expr");
        // ruleid: vygl.java.struts.ognl-valuestack-findvalue
        return stack.findString(expr, String.class);
    }

    public void setFromParam(HttpServletRequest req) {
        String prop = req.getParameter("prop");
        // ruleid: vygl.java.struts.ognl-valuestack-findvalue
        stack.setValue(prop, "value");
    }

    public Object safeStatic() {
        // ok: vygl.java.struts.ognl-valuestack-findvalue
        return stack.findValue("currentUser.email");
    }
}
