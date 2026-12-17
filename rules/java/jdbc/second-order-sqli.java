package jdbc;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;

public class second_order_sqli {

    private Connection conn;

    public void propagate(ResultSet rs) throws Exception {
        String username = rs.getString("username");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.second-order-sqli
        stmt.executeUpdate("UPDATE audit SET who = '" + username + "'");
    }

    public ResultSet lookup(ResultSet rs) throws Exception {
        Object tenant = rs.getObject("tenant");
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.second-order-sqli
        return stmt.executeQuery("SELECT * FROM data WHERE tenant = '" + tenant + "'");
    }

    public void toPrepared(ResultSet rs) throws Exception {
        String username = rs.getString("username");
        // ruleid: vygl.java.jdbc.second-order-sqli
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM audit WHERE who = '" + username + "'");
        ps.execute();
    }

    public String toNativeSql(ResultSet rs) throws Exception {
        String tbl = rs.getString("tbl");
        // ruleid: vygl.java.jdbc.second-order-sqli
        return conn.nativeSQL("SELECT * FROM " + tbl);
    }

    public void safeReparam(ResultSet rs) throws Exception {
        String username = rs.getString("username");
        PreparedStatement ps = conn.prepareStatement("UPDATE audit SET who = ?");
        ps.setString(1, username);
        // ok: vygl.java.jdbc.second-order-sqli
        ps.executeUpdate();
    }
}
