public class SessionDoworkStatementInjectionAudit {
    public void bad(String taint) throws Exception {
        java.sql.Statement st = null;
        // ruleid: vygl.java.hibernate.session-dowork-statement-injection-audit
        st.executeQuery(taint);
    }

    public void good() throws Exception {
        java.sql.Statement st = null;
        // ok: vygl.java.hibernate.session-dowork-statement-injection-audit
        st.executeQuery("safe");
    }
}
