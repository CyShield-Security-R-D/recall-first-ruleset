package jdbc;

import java.sql.Connection;
import java.sql.DriverManager;
import javax.servlet.http.HttpServletRequest;

public class connection_url_from_input {

    public Connection connect(HttpServletRequest req) throws Exception {
        String url = req.getParameter("jdbcUrl");
        // ruleid: vygl.java.jdbc.connection-url-from-input
        return DriverManager.getConnection(url);
    }

    public Connection connectWithCreds(HttpServletRequest req) throws Exception {
        String host = req.getParameter("host");
        String url = "jdbc:mysql://" + host + "/app";
        // ruleid: vygl.java.jdbc.connection-url-from-input
        return DriverManager.getConnection(url, "user", "pass");
    }

    public Connection connectFromHeader(HttpServletRequest req) throws Exception {
        String url = req.getHeader("X-Jdbc-Url");
        // ruleid: vygl.java.jdbc.connection-url-from-input
        return DriverManager.getConnection(url, "user", "pass");
    }

    public Connection connectFromStream(HttpServletRequest req) throws Exception {
        String url = new String(req.getInputStream().readAllBytes());
        // ruleid: vygl.java.jdbc.connection-url-from-input
        return DriverManager.getConnection(url);
    }

    public Connection safeConfig() throws Exception {
        String url = System.getenv("DB_URL");
        // ok: vygl.java.jdbc.connection-url-from-input
        return DriverManager.getConnection(url, "user", "pass");
    }

    public Connection safeConstant() throws Exception {
        // ok: vygl.java.jdbc.connection-url-from-input
        return DriverManager.getConnection("jdbc:postgresql://db/app", "user", "pass");
    }
}
