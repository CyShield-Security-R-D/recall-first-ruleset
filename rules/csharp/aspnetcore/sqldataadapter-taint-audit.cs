using System;

public class SqldataadapterTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.sqldataadapter-taint-audit
        new SqlDataAdapter(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.sqldataadapter-taint-audit
        new SqlDataAdapter("safe");
    }
}
