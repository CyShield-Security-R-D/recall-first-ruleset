public class PreparedStatementConcatAudit {
    public void bad(String taint) throws Exception {
        java.sql.Connection c = null;
        // ruleid: vygl.java.jdbc.prepared-statement-concat-audit
        c.prepareStatement(taint);
    }

    public void good() throws Exception {
        java.sql.Connection c = null;
        // ok: vygl.java.jdbc.prepared-statement-concat-audit
        c.prepareStatement("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        java.sql.Connection c = null;
        // ok: vygl.java.jdbc.prepared-statement-concat-audit
        c.prepareStatement(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        java.sql.Connection c = null;
        // ruleid: vygl.java.jdbc.prepared-statement-concat-audit
        c.prepareStatement(hidden);
    }
}
