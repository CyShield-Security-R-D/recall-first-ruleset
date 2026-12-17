package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import com.opensymphony.xwork2.util.TextParseUtil;
import com.opensymphony.xwork2.util.ValueStack;
import javax.servlet.http.HttpServletRequest;
import org.apache.struts2.ServletActionContext;

public class GreetingAction extends ActionSupport {

    private ValueStack stack;

    public String fromRequest(HttpServletRequest req) {
        String template = req.getParameter("template");
        // ruleid: vygl.java.struts.ognl-textparseutil-translatevariables
        return TextParseUtil.translateVariables(template, stack);
    }

    public String fromServletActionContext() {
        String name = ServletActionContext.getRequest().getParameter("name");
        String greeting = "Hello " + name;
        // ruleid: vygl.java.struts.ognl-textparseutil-translatevariables
        return TextParseUtil.translateVariables(greeting, stack);
    }

    public String fromActionContext() {
        Object raw = com.opensymphony.xwork2.ActionContext.getContext().getParameters().get("msg");
        // ruleid: vygl.java.struts.ognl-textparseutil-translatevariables
        return TextParseUtil.translateVariables(String.valueOf(raw), stack);
    }

    public String safeStatic() {
        // ok: vygl.java.struts.ognl-textparseutil-translatevariables
        return TextParseUtil.translateVariables("Welcome to the dashboard", stack);
    }
}
