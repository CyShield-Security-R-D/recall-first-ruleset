using System;

public class RepodbRawqueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.repodb-rawquery-taint-audit
        conn.ExecuteQuery(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.repodb-rawquery-taint-audit
        conn.ExecuteQuery("safe");
    }
}
