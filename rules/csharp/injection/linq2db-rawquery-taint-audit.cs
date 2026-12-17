using System;

public class Linq2dbRawqueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.linq2db-rawquery-taint-audit
        db.Query<t>(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.linq2db-rawquery-taint-audit
        db.Query<t>("safe");
    }
}
