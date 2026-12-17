public class JdbctemplateSqliAudit {
    public void bad(String taint) throws Exception {
        org.springframework.jdbc.core.JdbcTemplate t = null;
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli-audit
        t.query(taint);
    }

    public void good() throws Exception {
        org.springframework.jdbc.core.JdbcTemplate t = null;
        // ok: vygl.java.jdbc.jdbctemplate-sqli-audit
        t.query("safe");
    }
}
