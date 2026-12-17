package com.example.config;

import org.hibernate.cfg.Configuration;
import org.hibernate.cfg.Environment;
import java.util.Properties;

public class HibernateBootstrap {

    public Configuration buildDangerous() {
        Properties props = new Properties();
        // ruleid: vygl.java.hibernate.hbm2ddl-auto-destructive
        props.setProperty("hibernate.hbm2ddl.auto", "create-drop");
        Configuration cfg = new Configuration();
        cfg.setProperties(props);
        return cfg;
    }

    public Configuration buildUpdate() {
        Configuration cfg = new Configuration();
        // ruleid: vygl.java.hibernate.hbm2ddl-auto-destructive
        cfg.setProperty(Environment.HBM2DDL_AUTO, "update");
        return cfg;
    }

    public Configuration buildSafe() {
        Properties props = new Properties();
        // ok: vygl.java.hibernate.hbm2ddl-auto-destructive
        props.setProperty("hibernate.hbm2ddl.auto", "validate");
        Configuration cfg = new Configuration();
        cfg.setProperties(props);
        return cfg;
    }
}
