using System;

public class RequestToQuerymultipleTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.dapper.request-to-querymultiple-taint-audit
        conn.QueryMultiple(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.dapper.request-to-querymultiple-taint-audit
        conn.QueryMultiple("safe");
    }
}
