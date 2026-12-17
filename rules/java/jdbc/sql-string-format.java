package jdbc;

import java.sql.Connection;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.Statement;
import org.springframework.jdbc.core.JdbcTemplate;
import javax.persistence.EntityManager;

public class sql_string_format {

    private Connection conn;
    private JdbcTemplate jdbc;
    private EntityManager em;

    public ResultSet query(String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.sql-string-format
        return stmt.executeQuery(String.format("SELECT * FROM users WHERE name = '%s'", name));
    }

    public void update(String role, int id) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.sql-string-format
        stmt.executeUpdate(String.format("UPDATE users SET role='%s' WHERE id=%d", role, id));
    }

    public void prep(String col) throws Exception {
        // ruleid: vygl.java.jdbc.sql-string-format
        PreparedStatement ps = conn.prepareStatement(String.format("SELECT * FROM t ORDER BY %s", col));
        ps.execute();
    }

    public void largeUpdate(String name) throws Exception {
        Statement stmt = conn.createStatement();
        // ruleid: vygl.java.jdbc.sql-string-format
        stmt.executeLargeUpdate(String.format("UPDATE users SET x='%s'", name));
    }

    public void jdbcTemplate(String name) {
        // ruleid: vygl.java.jdbc.sql-string-format
        jdbc.queryForList(String.format("SELECT * FROM users WHERE name = '%s'", name));
    }

    public void entityManager(String name) {
        // ruleid: vygl.java.jdbc.sql-string-format
        em.createNativeQuery(String.format("SELECT * FROM users WHERE name = '%s'", name)).getResultList();
    }

    public ResultSet safe(String name) throws Exception {
        PreparedStatement ps = conn.prepareStatement("SELECT * FROM users WHERE name = ?");
        ps.setString(1, name);
        // ok: vygl.java.jdbc.sql-string-format
        return ps.executeQuery();
    }
}
