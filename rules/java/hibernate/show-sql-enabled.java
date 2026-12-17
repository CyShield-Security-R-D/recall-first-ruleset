package com.example.config;

import org.hibernate.cfg.Environment;
import java.util.Properties;

public class LoggingConfig {

    public Properties debugProps() {
        Properties props = new Properties();
        // ruleid: vygl.java.hibernate.show-sql-enabled
        props.setProperty("hibernate.show_sql", "true");
        return props;
    }

    public Properties debugViaConstant() {
        Properties props = new Properties();
        // ruleid: vygl.java.hibernate.show-sql-enabled
        props.setProperty(Environment.SHOW_SQL, "true");
        return props;
    }

    public Properties prodProps() {
        Properties props = new Properties();
        // ok: vygl.java.hibernate.show-sql-enabled
        props.setProperty("hibernate.show_sql", "false");
        return props;
    }
}
