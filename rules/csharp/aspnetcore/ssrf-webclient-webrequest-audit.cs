using System;

public class SsrfWebclientWebrequestAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest-audit
        WebRequest.Create(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-webclient-webrequest-audit
        WebRequest.Create("safe");
    }
}
