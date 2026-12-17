import org.springframework.stereotype.Component;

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

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        org.springframework.jdbc.core.JdbcTemplate t = null;
        // ok: vygl.java.jdbc.jdbctemplate-sqli-audit
        t.query(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        org.springframework.jdbc.core.JdbcTemplate t = null;
        // ruleid: vygl.java.jdbc.jdbctemplate-sqli-audit
        t.query(hidden);
    }
}
