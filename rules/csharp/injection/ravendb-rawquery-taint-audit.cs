using System;

public class RavendbRawqueryTaintAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.ravendb-rawquery-taint-audit
        session.Advanced.RawQuery<t>(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.ravendb-rawquery-taint-audit
        session.Advanced.RawQuery<t>("safe");
    }
}
