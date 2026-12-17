public class StatementSqliAudit {
    public void bad(String taint) throws Exception {
        java.sql.Statement s = null;
        // ruleid: vygl.java.jdbc.statement-sqli-audit
        s.executeQuery(taint);
    }

    public void good() throws Exception {
        java.sql.Statement s = null;
        // ok: vygl.java.jdbc.statement-sqli-audit
        s.executeQuery("safe");
    }
}
