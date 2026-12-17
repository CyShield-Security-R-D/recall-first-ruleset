using System;

public class NhibernateRawqueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.nhibernate-rawquery-taint-audit
        session.CreateSQLQuery(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.nhibernate-rawquery-taint-audit
        session.CreateSQLQuery("safe");
    }
}
