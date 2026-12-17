package jdbc;

import java.sql.Connection;
import java.sql.DriverManager;
import java.util.Properties;
import org.postgresql.ds.PGSimpleDataSource;

public class hardcoded_password_property {

    public Connection viaProps() throws Exception {
        Properties props = new Properties();
        props.setProperty("user", "appuser");
        // ruleid: vygl.java.jdbc.hardcoded-password-property
        props.setProperty("password", "S3cr3tP@ss");
        return DriverManager.getConnection("jdbc:postgresql://db/app", props);
    }

    public void viaPut() throws Exception {
        Properties props = new Properties();
        // ruleid: vygl.java.jdbc.hardcoded-password-property
        props.put("password", "hunter2");
    }

    public void viaDataSource() throws Exception {
        PGSimpleDataSource ds = new PGSimpleDataSource();
        // ruleid: vygl.java.jdbc.hardcoded-password-property
        ds.setPassword("rootpw");
    }

    public Connection safe() throws Exception {
        Properties props = new Properties();
        props.setProperty("user", "appuser");
        // ok: vygl.java.jdbc.hardcoded-password-property
        props.setProperty("password", System.getenv("DB_PASS"));
        return DriverManager.getConnection("jdbc:postgresql://db/app", props);
    }
}
