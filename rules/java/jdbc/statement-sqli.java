package jdbc;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.Cookie;
import org.springframework.web.bind.annotation.RequestParam;

public class statement_sqli {

    private Connection conn;

    public ResultSet search(HttpServletRequest req) throws Exception {
        String name = req.getParameter("name");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        return stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public void delete(HttpServletRequest req) throws Exception {
        String id = req.getParameter("id");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        stmt.executeUpdate("DELETE FROM users WHERE id = " + id);
    }

    public void any(HttpServletRequest req) throws Exception {
        String tbl = req.getHeader("X-Table");
        Statement stmt = conn.createStatement();
        String sql = "DROP TABLE " + tbl;
        // ruleid: vygl.java.jdbc.statement-sqli
        stmt.execute(sql);
    }

    public void batch(HttpServletRequest req) throws Exception {
        String role = req.getParameter("role");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        stmt.addBatch("UPDATE users SET role = '" + role + "'");
    }

    public void largeUpdateFlag(HttpServletRequest req) throws Exception {
        String id = req.getParameter("id");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        stmt.executeLargeUpdate("DELETE FROM users WHERE id = " + id, Statement.RETURN_GENERATED_KEYS);
    }

    public void updateWithFlag(HttpServletRequest req) throws Exception {
        String id = req.getParameter("id");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        stmt.executeUpdate("DELETE FROM users WHERE id = " + id, Statement.NO_GENERATED_KEYS);
    }

    public String nativeSql(HttpServletRequest req) throws Exception {
        String tbl = req.getHeader("X-Table");
        // ruleid: vygl.java.jdbc.statement-sqli
        return conn.nativeSQL("SELECT * FROM " + tbl);
    }

    public ResultSet fromCookie(HttpServletRequest req) throws Exception {
        Cookie[] cks = req.getCookies();
        String name = cks[0].getValue();
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        return stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public ResultSet fromRequestParam(@RequestParam String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-sqli
        return stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public ResultSet safePrepared(HttpServletRequest req) throws Exception {
        String name = req.getParameter("name");
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?");
        ps.setString(1, name);
        // ok: vygl.java.jdbc.statement-sqli
        return ps.executeQuery();
    }

    public ResultSet safeConstant() throws Exception {
        Statement stmt = conn.createStatement();
        // ok: vygl.java.jdbc.statement-sqli
        return stmt.executeQuery("SELECT * FROM users");
    }
}
