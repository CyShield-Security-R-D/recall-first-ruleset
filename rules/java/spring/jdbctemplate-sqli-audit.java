public class JdbctemplateSqliAudit {
    public void bad(String taint) throws Exception {
        org.springframework.jdbc.core.JdbcTemplate jdbc = null;
        // ruleid: vygl.java.spring.jdbctemplate-sqli-audit
        jdbc.query(taint);
    }

    public void good() throws Exception {
        org.springframework.jdbc.core.JdbcTemplate jdbc = null;
        // ok: vygl.java.spring.jdbctemplate-sqli-audit
        jdbc.query("safe");
    }
}
