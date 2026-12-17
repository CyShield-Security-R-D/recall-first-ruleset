using System;

public class ServicestackOrmliteTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.servicestack-ormlite-taint-audit
        db.SqlList<t>(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.servicestack-ormlite-taint-audit
        db.SqlList<t>("safe");
    }
}
