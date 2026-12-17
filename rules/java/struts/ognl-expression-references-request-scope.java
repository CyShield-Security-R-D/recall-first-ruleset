package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import com.opensymphony.xwork2.util.ValueStack;

public class DynamicLabelAction extends ActionSupport {

    private ValueStack stack;

    public Object renderParameterLabel() {
        // ruleid: vygl.java.struts.ognl-expression-references-request-scope
        String expr = "%{#parameters.label[0]}";
        return stack.findValue(expr);
    }

    public Object renderRequestAttr() {
        // ruleid: vygl.java.struts.ognl-expression-references-request-scope
        return stack.findValue("${#request['user'].name}");
    }

    public Object renderStaticProperty() {
        // ok: vygl.java.struts.ognl-expression-references-request-scope
        return stack.findValue("%{currentUser.displayName}");
    }
}
