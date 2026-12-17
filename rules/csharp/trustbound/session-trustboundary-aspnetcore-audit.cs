using System;

public class SessionTrustboundaryAspnetcoreAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore-audit
        session.SetString(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore-audit
        session.SetString("safe");
    }
}
