package jdbc;

import java.sql.CallableStatement;
import java.sql.Connection;
import java.sql.PreparedStatement;

public class prepared_statement_concat_any {

    private Connection conn;

    public void byRole(String role) throws Exception {
        // ruleid: vygl.java.jdbc.prepared-statement-concat-any
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE role = '" + role + "'");
        ps.execute();
    }

    public void sorted(String col) throws Exception {
        String base = "SELECT * FROM users ORDER BY ";
        // ruleid: vygl.java.jdbc.prepared-statement-concat-any
        PreparedStatement ps = conn.prepareStatement(base + col, PreparedStatement.RETURN_GENERATED_KEYS);
        ps.execute();
    }

    public void call(String proc) throws Exception {
        // ruleid: vygl.java.jdbc.prepared-statement-concat-any
        CallableStatement cs = conn.prepareCall("{ call " + proc + "() }");
        cs.execute();
    }

    public String nativeSql(String tbl) throws Exception {
        // ruleid: vygl.java.jdbc.prepared-statement-concat-any
        return conn.nativeSQL("SELECT * FROM " + tbl);
    }

    public void safe(String role) throws Exception {
        // ok: vygl.java.jdbc.prepared-statement-concat-any
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE role = ?");
        ps.setString(1, role);
        ps.execute();
    }
}
