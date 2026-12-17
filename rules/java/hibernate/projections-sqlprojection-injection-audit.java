public class ProjectionsSqlprojectionInjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.hibernate.projections-sqlprojection-injection-audit
        org.hibernate.criterion.Projections.sqlProjection(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.hibernate.projections-sqlprojection-injection-audit
        org.hibernate.criterion.Projections.sqlProjection("safe");
    }
}
