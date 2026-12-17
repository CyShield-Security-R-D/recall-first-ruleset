using System.Security.Claims;

using System;

public class TrustedStoreTrustboundaryAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        identity.AddClaims(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        identity.AddClaims("safe");
    }

    // a value that is not a parameter is outside the audit premise
    public void Local()
    {
        string local = Environment.MachineName;
        // ok: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        identity.AddClaims(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void ViaDto(System.Collections.Generic.KeyValuePair<int, string> dto)
    {
        Hidden(dto.Value);
    }

    private void Hidden(string hidden)
    {
        // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        identity.AddClaims(hidden);
    }
}

public static class TrustedStoreTrustboundaryAuditExtensions
{
    // a private extension method is reached through a receiver (`self.Reach(x)`), which
    // intrafile analysis does not follow: its parameter is caller-supplied
    private static void Reach(this object self, string taint)
    {
        // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary-audit
        identity.AddClaims(taint);
    }
}
