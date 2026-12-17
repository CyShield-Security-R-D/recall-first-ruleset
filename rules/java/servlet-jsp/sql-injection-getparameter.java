import java.io.IOException;
import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import javax.servlet.http.HttpServlet;
import javax.servlet.http.HttpServletRequest;
import javax.servlet.http.HttpServletResponse;
import javax.servlet.http.Cookie;
import javax.persistence.EntityManager;

public class SqlInjectionGetParameter extends HttpServlet {

    private Connection conn;
    private EntityManager em;

    protected void doGet(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String userId = request.getParameter("id");

        try {
            Statement stmt = conn.createStatement();
            // ruleid: vygl.java.servlet-jsp.sql-injection-getparameter
            ResultSet rs = stmt.executeQuery("SELECT * FROM users WHERE id = '" + userId + "'");
            while (rs.next()) {
                response.getWriter().write(rs.getString("name"));
            }
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    protected void doPost(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String userId = request.getParameter("id");

        try {
            // ok: vygl.java.servlet-jsp.sql-injection-getparameter
            PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE id = ?");
            ps.setString(1, userId);
            ResultSet rs = ps.executeQuery();
            while (rs.next()) {
                response.getWriter().write(rs.getString("name"));
            }
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    protected void prepared(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String userId = request.getParameter("id");
        try {
            // ruleid: vygl.java.servlet-jsp.sql-injection-getparameter
            PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE id = '" + userId + "'");
            ps.execute();
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    protected void jpa(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        String userId = request.getParameter("id");
        // ruleid: vygl.java.servlet-jsp.sql-injection-getparameter
        em.createNativeQuery("SELECT * FROM users WHERE id = '" + userId + "'").getResultList();
    }

    protected void fromCookie(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        Cookie[] cks = request.getCookies();
        String userId = cks[0].getValue();
        try {
            Statement stmt = conn.createStatement();
            // ruleid: vygl.java.servlet-jsp.sql-injection-getparameter
            stmt.executeUpdate("DELETE FROM users WHERE id = '" + userId + "'");
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    protected void doPut(HttpServletRequest request, HttpServletResponse response)
            throws IOException {
        // numeric coercion neutralizes the taint
        int id = Integer.parseInt(request.getParameter("id"));
        try {
            Statement stmt = conn.createStatement();
            // ok: vygl.java.servlet-jsp.sql-injection-getparameter
            ResultSet rs = stmt.executeQuery("SELECT * FROM users WHERE id = " + id);
            rs.next();
        } catch (Exception e) {
            response.sendError(500);
        }
    }

    // update(tainted, ...) on a receiver that is not a JDBC template (a message digest) is not SQL;
    // a template whose declaration is not visible here is still recognised by its name.
    protected void doPut(HttpServletRequest request, HttpServletResponse response) throws IOException, java.security.GeneralSecurityException {
        String v = request.getParameter("v");
        java.security.MessageDigest digest = java.security.MessageDigest.getInstance("SHA-256");
        // todook: vygl.java.servlet-jsp.sql-injection-getparameter
        digest.update(v.getBytes(), 0, 4);
        // ruleid: vygl.java.servlet-jsp.sql-injection-getparameter
        this.auditJdbcTemplate.update("DELETE FROM audit WHERE who = '" + v + "'", 1);
        // Commons DbUtils: QueryRunner.update(sql) is a SQL sink like the Spring template.
        org.apache.commons.dbutils.QueryRunner run = new org.apache.commons.dbutils.QueryRunner();
        // ruleid: vygl.java.servlet-jsp.sql-injection-getparameter
        run.update("DELETE FROM audit WHERE who = '" + v + "'");
    }
}
