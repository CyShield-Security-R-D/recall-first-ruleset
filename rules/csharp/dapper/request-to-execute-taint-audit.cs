using System;

public class RequestToExecuteTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.dapper.request-to-execute-taint-audit
        conn.Execute(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.dapper.request-to-execute-taint-audit
        conn.Execute("safe");
    }
}
