package jdbc;

import java.sql.Connection;
import java.sql.DriverManager;

public class hardcoded_password_in_jdbc_url {

    public Connection queryParamUrl() throws Exception {
        // ruleid: vygl.java.jdbc.hardcoded-password-in-jdbc-url
        String url = "jdbc:mysql://localhost:3306/app?user=root&password=hunter2";
        return DriverManager.getConnection(url);
    }

    public Connection userInfoUrl() throws Exception {
        // ruleid: vygl.java.jdbc.hardcoded-password-in-jdbc-url
        String url = "jdbc:postgresql://admin:S3cret@db.internal:5432/app";
        return DriverManager.getConnection(url);
    }

    public Connection pwdParam() throws Exception {
        // ruleid: vygl.java.jdbc.hardcoded-password-in-jdbc-url
        return DriverManager.getConnection("jdbc:sqlserver://h;user=sa;pwd=Adm1n!;");
    }

    public Connection safeNoCreds() throws Exception {
        // ok: vygl.java.jdbc.hardcoded-password-in-jdbc-url
        String url = "jdbc:postgresql://db.internal:5432/app";
        String pass = System.getenv("DB_PASS");
        return DriverManager.getConnection(url, "appuser", pass);
    }
}
