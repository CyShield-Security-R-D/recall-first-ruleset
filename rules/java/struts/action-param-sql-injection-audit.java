public class ActionParamSqlInjectionAudit {
    public void bad(String taint) throws Exception {
        java.sql.Statement st = null;
        // ruleid: vygl.java.struts.action-param-sql-injection-audit
        st.executeQuery(taint);
    }

    public void good() throws Exception {
        java.sql.Statement st = null;
        // ok: vygl.java.struts.action-param-sql-injection-audit
        st.executeQuery("safe");
    }
}
