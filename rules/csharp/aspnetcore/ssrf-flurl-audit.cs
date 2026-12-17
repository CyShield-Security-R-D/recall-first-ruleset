using Flurl.Http;

using System;

public class SsrfFlurlAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-flurl-audit
        taint.GetAsync();
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-flurl-audit
        "safe".GetAsync();
    }

    // a value that is not a parameter is outside the audit premise
    public void Local()
    {
        string local = Environment.MachineName;
        // ok: vygl.csharp.aspnetcore.ssrf-flurl-audit
        local.GetAsync();
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void ViaDto(System.Collections.Generic.KeyValuePair<int, string> dto)
    {
        Hidden(dto.Value);
    }

    private void Hidden(string hidden)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-flurl-audit
        hidden.GetAsync();
    }
}

public static class SsrfFlurlAuditExtensions
{
    // a private extension method is reached through a receiver (`self.Reach(x)`), which
    // intrafile analysis does not follow: its parameter is caller-supplied
    private static void Reach(this object self, string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-flurl-audit
        taint.GetAsync();
    }
}
