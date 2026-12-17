package jdbc;

import java.sql.Connection;
import java.sql.DriverManager;

public class hardcoded_getconnection_credentials {

    public Connection connect() throws Exception {
        String url = "jdbc:postgresql://db.internal:5432/app";
        // ruleid: vygl.java.jdbc.hardcoded-getconnection-credentials
        return DriverManager.getConnection(url, "appuser", "S3cr3tP@ss");
    }

    public Connection connectLiteralUser() throws Exception {
        // ruleid: vygl.java.jdbc.hardcoded-getconnection-credentials
        return DriverManager.getConnection("jdbc:mysql://localhost/app", "root", "rootpw");
    }

    public Connection safeEnv() throws Exception {
        String url = System.getenv("DB_URL");
        String user = System.getenv("DB_USER");
        String pass = System.getenv("DB_PASS");
        // ok: vygl.java.jdbc.hardcoded-getconnection-credentials
        return DriverManager.getConnection(url, user, pass);
    }
}
