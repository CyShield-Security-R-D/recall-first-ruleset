using System;

public class SsrfRestsharpAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp-audit
        new RestClient(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-restsharp-audit
        new RestClient("safe");
    }
}
