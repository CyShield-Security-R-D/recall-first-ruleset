using System;

public class RequestToQueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.dapper.request-to-query-taint-audit
        conn.Query(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.dapper.request-to-query-taint-audit
        conn.Query("safe");
    }
}
