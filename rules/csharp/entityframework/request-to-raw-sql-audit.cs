using System;

public class RequestToRawSqlAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.entityframework.request-to-raw-sql-audit
        set.FromSqlRaw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.entityframework.request-to-raw-sql-audit
        set.FromSqlRaw("safe");
    }
}
