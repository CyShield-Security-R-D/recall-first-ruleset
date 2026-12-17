public class DslcontextPlainSqlInjectionAudit {
    public void bad(String taint) throws Exception {
        org.jooq.DSLContext d = null;
        // ruleid: vygl.java.jooq.dslcontext-plain-sql-injection-audit
        d.fetch(taint);
    }

    public void good() throws Exception {
        org.jooq.DSLContext d = null;
        // ok: vygl.java.jooq.dslcontext-plain-sql-injection-audit
        d.fetch("safe");
    }
}
