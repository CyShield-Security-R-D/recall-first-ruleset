using System;

public class SsrfHttpclientAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient-audit
        client.GetAsync(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-httpclient-audit
        client.GetAsync("safe");
    }
}
