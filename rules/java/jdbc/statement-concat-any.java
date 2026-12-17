package jdbc;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;

public class statement_concat_any {

    private Connection conn;

    public ResultSet byName(String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-concat-any
        return stmt.executeQuery("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public void del(int id) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-concat-any
        stmt.executeUpdate("DELETE FROM users WHERE id = " + id);
    }

    public void batch(String role) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-concat-any
        stmt.addBatch("UPDATE users SET role = '" + role + "'");
    }

    public void updateWithFlag(int id) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-concat-any
        stmt.executeUpdate("DELETE FROM users WHERE id = " + id, Statement.NO_GENERATED_KEYS);
    }

    public void largeUpdate(String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.statement-concat-any
        stmt.executeLargeUpdate("UPDATE users SET x = '" + name + "'");
    }

    public String nativeSql(String tbl) throws Exception {
        // ruleid: vygl.java.jdbc.statement-concat-any
        return conn.nativeSQL("SELECT * FROM " + tbl);
    }

    public ResultSet safeConstant() throws Exception {
        Statement stmt = conn.createStatement();
        // ok: vygl.java.jdbc.statement-concat-any
        return stmt.executeQuery("SELECT * FROM users");
    }

    public ResultSet safePrepared(String name) throws Exception {
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?");
        ps.setString(1, name);
        // ok: vygl.java.jdbc.statement-concat-any
        return ps.executeQuery();
    }
}
