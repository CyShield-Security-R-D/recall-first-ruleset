package jdbc;

import java.util.List;
import java.util.Map;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.namedparam.NamedParameterJdbcTemplate;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.PathVariable;

public class jdbctemplate_sqli {

    private JdbcTemplate jdbc;
    private NamedParameterJdbcTemplate namedJdbc;

    public List<?> search(@RequestParam String name) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.queryForList("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public int del(@RequestParam String id) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.update("DELETE FROM users WHERE id = " + id);
    }

    public Object one(@RequestParam String email) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.queryForObject("SELECT id FROM users WHERE email = '" + email + "'", Long.class);
    }

    public Map<String, Object> oneMap(@RequestParam String id) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.queryForMap("SELECT * FROM users WHERE id = " + id);
    }

    public int forInt(@PathVariable String id) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.queryForInt("SELECT count(*) FROM users WHERE id = " + id);
    }

    public void exec(@RequestParam String tbl) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        jdbc.execute("DROP TABLE " + tbl);
    }

    public List<?> named(@RequestParam String name) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        return namedJdbc.queryForList("SELECT * FROM users WHERE name = '" + name + "'", java.util.Collections.emptyMap());
    }

    public void rowSet(@RequestParam String name) {
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        jdbc.queryForRowSet("SELECT * FROM users WHERE name = '" + name + "'");
    }

    public List<?> safeParam(@RequestParam String name) {
        // ok: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.queryForList("SELECT * FROM users WHERE name = ?", name);
    }

    public List<?> safeConstant() {
        // ok: vygl.java.jdbc.jdbctemplate-sqli
        return jdbc.queryForList("SELECT * FROM users");
    }

    // update(tainted, ...) on a receiver that is not a JDBC template (a message digest) is not SQL;
    // a template whose declaration is not visible here is still recognised by its name.
    public void notSql(@RequestParam String v) throws Exception {
        java.security.MessageDigest digest = java.security.MessageDigest.getInstance("SHA-256");
        // ok: vygl.java.jdbc.jdbctemplate-sqli
        digest.update(v.getBytes(), 0, 4);
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        this.auditJdbcTemplate.update("DELETE FROM audit WHERE who = '" + v + "'", 1);
        // Commons DbUtils: QueryRunner.update(sql) is a SQL sink like the Spring template.
        org.apache.commons.dbutils.QueryRunner run = new org.apache.commons.dbutils.QueryRunner();
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli
        run.update("DELETE FROM audit WHERE who = '" + v + "'");
    }
}
