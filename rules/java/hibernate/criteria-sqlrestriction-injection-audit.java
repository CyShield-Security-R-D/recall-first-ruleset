public class CriteriaSqlrestrictionInjectionAudit {
    public void bad(String taint) throws Exception {
        // ruleid: vygl.java.hibernate.criteria-sqlrestriction-injection-audit
        org.hibernate.criterion.Restrictions.sqlRestriction(taint);
    }

    public void good() throws Exception {
        // ok: vygl.java.hibernate.criteria-sqlrestriction-injection-audit
        org.hibernate.criterion.Restrictions.sqlRestriction("safe");
    }
}
