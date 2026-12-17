package com.example.config;

import com.opensymphony.xwork2.ognl.OgnlUtil;
import com.opensymphony.xwork2.ognl.SecurityMemberAccess;

public class StrutsHardening {

    public void weaken(OgnlUtil ognlUtil) {
        // ruleid: vygl.java.struts.ognl-allowlist-disabled
        ognlUtil.setExcludedClasses("");
    }

    public void weakenPackages(OgnlUtil ognlUtil) {
        // ruleid: vygl.java.struts.ognl-allowlist-disabled
        ognlUtil.setExcludedPackageNames("");
    }

    public void allowStatic(SecurityMemberAccess sma) {
        // ruleid: vygl.java.struts.ognl-allowlist-disabled
        sma.setAllowStaticMethodAccess(true);
    }

    public void hardened(OgnlUtil ognlUtil) {
        // ok: vygl.java.struts.ognl-allowlist-disabled
        ognlUtil.setExcludedClasses("java.lang.Runtime,java.lang.ProcessBuilder");
    }
}
