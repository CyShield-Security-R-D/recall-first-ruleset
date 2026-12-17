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
}
