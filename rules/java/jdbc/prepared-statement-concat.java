package jdbc;

import java.sql.CallableStatement;
import java.sql.Connection;
import java.sql.PreparedStatement;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.Cookie;
import org.springframework.web.bind.annotation.PathVariable;

public class prepared_statement_concat {

    private Connection conn;

    public void byRole(HttpServletRequest req) throws Exception {
        String role = req.getParameter("role");
        // ruleid: vygl.java.jdbc.prepared-statement-concat
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE role = '" + role + "'");
        ps.execute();
    }

    public void withFlags(HttpServletRequest req) throws Exception {
        String col = req.getHeader("X-Sort");
        String sql = "SELECT * FROM users ORDER BY " + col;
        // ruleid: vygl.java.jdbc.prepared-statement-concat
        PreparedStatement ps = conn.prepareStatement(sql, PreparedStatement.RETURN_GENERATED_KEYS);
        ps.execute();
    }

    public void proc(HttpServletRequest req) throws Exception {
        String p = req.getParameter("proc");
        // ruleid: vygl.java.jdbc.prepared-statement-concat
        CallableStatement cs = conn.prepareCall("{ call " + p + "() }");
        cs.execute();
    }

    public String nativeSql(HttpServletRequest req) throws Exception {
        String tbl = req.getQueryString();
        // ruleid: vygl.java.jdbc.prepared-statement-concat
        return conn.nativeSQL("SELECT * FROM " + tbl);
    }

    public void fromCookie(HttpServletRequest req) throws Exception {
        Cookie[] cks = req.getCookies();
        String role = cks[0].getValue();
        // ruleid: vygl.java.jdbc.prepared-statement-concat
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE role = '" + role + "'");
        ps.execute();
    }

    public void fromPathVariable(@PathVariable String id) throws Exception {
        // ruleid: vygl.java.jdbc.prepared-statement-concat
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE id = " + id);
        ps.execute();
    }

    public void safe(HttpServletRequest req) throws Exception {
        String role = req.getParameter("role");
        // ok: vygl.java.jdbc.prepared-statement-concat
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE role = ?");
        ps.setString(1, role);
        ps.execute();
    }
}
