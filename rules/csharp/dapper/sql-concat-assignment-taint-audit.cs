using System;

public class SqlConcatAssignmentTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.dapper.sql-concat-assignment-taint-audit
        conn.Query(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.dapper.sql-concat-assignment-taint-audit
        conn.Query("safe");
    }
}
