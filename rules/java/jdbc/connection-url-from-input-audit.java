public class ConnectionUrlFromInputAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.jdbc.connection-url-from-input-audit
        java.sql.DriverManager.getConnection(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.jdbc.connection-url-from-input-audit
        java.sql.DriverManager.getConnection("safe");
    }
}
