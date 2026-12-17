import org.hibernate.Session;

public class SessionDoworkStatementInjectionAudit {
    public void bad(String taint) throws Exception {
        java.sql.Connection cn = null;
        // ruleid: vygl.java.hibernate.session-dowork-statement-injection-audit
        cn.prepareStatement(taint);
    }

    public void good() throws Exception {
        java.sql.Connection cn = null;
        // ok: vygl.java.hibernate.session-dowork-statement-injection-audit
        cn.prepareStatement("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void local() throws Exception {
        String local = System.getProperty("user.dir");
        java.sql.Connection cn = null;
        // ok: vygl.java.hibernate.session-dowork-statement-injection-audit
        cn.prepareStatement(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void viaDto(java.util.Map.Entry<String, String> dto) throws Exception {
        hidden(dto.getValue());
    }

    private void hidden(String hidden) throws Exception {
        java.sql.Connection cn = null;
        // ruleid: vygl.java.hibernate.session-dowork-statement-injection-audit
        cn.prepareStatement(hidden);
    }
}
