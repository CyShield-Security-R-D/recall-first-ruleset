using System;

public class SsrfFlurlAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-flurl-audit
        url.GetAsync(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-flurl-audit
        url.GetAsync("safe");
    }
}
