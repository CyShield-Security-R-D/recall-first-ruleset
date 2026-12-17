package com.example.action;

import com.opensymphony.xwork2.ActionSupport;
import java.util.List;
import javax.servlet.http.HttpServletResponse;
import org.apache.struts2.dispatcher.ServletRedirectResult;

public class RedirectAction extends ActionSupport {

    private String returnUrl;

    public String getReturnUrl() {
        return returnUrl;
    }

    public void setReturnUrl(String returnUrl) {
        this.returnUrl = returnUrl;
    }

    public void redirectFromField(HttpServletResponse resp) throws Exception {
        // ruleid: vygl.java.struts.unvalidated-redirect-param
        resp.sendRedirect(getReturnUrl());
    }

    public void resultFromField(ServletRedirectResult result) {
        // ruleid: vygl.java.struts.unvalidated-redirect-param
        result.setLocation(getReturnUrl());
    }

    public void safeAllowlisted(HttpServletResponse resp, List<String> allow) throws Exception {
        String url = getReturnUrl();
        if (allow.contains(url)) {
            // ok: vygl.java.struts.unvalidated-redirect-param
            resp.sendRedirect(url);
        }
    }

    public void safeConstant(HttpServletResponse resp) throws Exception {
        // ok: vygl.java.struts.unvalidated-redirect-param
        resp.sendRedirect("/dashboard");
    }
}
