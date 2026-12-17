package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import com.opensymphony.xwork2.ognl.OgnlUtil;
import ognl.Ognl;
import javax.servlet.http.HttpServletRequest;

public class ExpressionAction extends ActionSupport {

    private OgnlUtil ognlUtil;

    public Object evalFromParam(HttpServletRequest req, Object root) throws Exception {
        String expr = req.getParameter("expr");
        // ruleid: vygl.java.struts.ognl-util-getvalue
        return ognlUtil.getValue(expr, getContext(), root);
    }

    public void setFromParam(HttpServletRequest req, Object root) throws Exception {
        String expr = req.getParameter("field");
        // ruleid: vygl.java.struts.ognl-util-getvalue
        ognlUtil.setValue(expr, getContext(), root, "x");
    }

    public Object rawOgnl(HttpServletRequest req, Object root) throws Exception {
        String expr = req.getParameter("q");
        // ruleid: vygl.java.struts.ognl-util-getvalue
        return Ognl.getValue(expr, root);
    }

    public Object parseFromParam(HttpServletRequest req) throws Exception {
        String expr = req.getParameter("p");
        // ruleid: vygl.java.struts.ognl-util-getvalue
        return Ognl.parseExpression(expr);
    }

    public Object safeConstant(Object root) throws Exception {
        // ok: vygl.java.struts.ognl-util-getvalue
        return ognlUtil.getValue("user.displayName", getContext(), root);
    }

    private java.util.Map<String, Object> getContext() {
        return new java.util.HashMap<>();
    }
}
