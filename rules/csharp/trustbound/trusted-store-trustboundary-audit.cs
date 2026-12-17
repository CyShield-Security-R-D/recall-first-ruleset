using System;

public class TrustedStoreTrustboundaryAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        ctx.Items.Add(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        ctx.Items.Add("safe");
    }
}
