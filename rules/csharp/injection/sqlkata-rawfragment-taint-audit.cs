using System;

public class SqlkataRawfragmentTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.sqlkata-rawfragment-taint-audit
        query.WhereRaw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.sqlkata-rawfragment-taint-audit
        query.WhereRaw("safe");
    }
}
