package com.example.config;

import java.util.Properties;

public class StrutsBootstrap {

    public void enableDmi(StrutsConfig cfg) {
        // ruleid: vygl.java.struts.dynamic-method-invocation-enabled
        cfg.setDynamicMethodInvocation(true);
    }

    public void enableViaProperties(Properties props) {
        // ruleid: vygl.java.struts.dynamic-method-invocation-enabled
        props.setProperty("struts.enable.DynamicMethodInvocation", "true");
    }

    public void disableDmi(StrutsConfig cfg) {
        // ok: vygl.java.struts.dynamic-method-invocation-enabled
        cfg.setDynamicMethodInvocation(false);
    }

    static class StrutsConfig {
        void setDynamicMethodInvocation(boolean enabled) {
        }
    }
}
