using System;

public class SessionTrustboundarySystemwebAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb-audit
        Session.Add(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.trustbound.session-trustboundary-systemweb-audit
        Session.Add("safe");
    }
}
