package com.example.config;

import java.util.Properties;

public class StrutsEnvConfig {

    public void enableDevMode(StrutsSettings settings) {
        // ruleid: vygl.java.struts.devmode-enabled
        settings.setDevMode(true);
    }

    public void enableViaProperties(Properties props) {
        // ruleid: vygl.java.struts.devmode-enabled
        props.setProperty("struts.devMode", "true");
    }

    public void productionMode(StrutsSettings settings) {
        // ok: vygl.java.struts.devmode-enabled
        settings.setDevMode(false);
    }

    static class StrutsSettings {
        void setDevMode(boolean enabled) {
        }
    }
}
