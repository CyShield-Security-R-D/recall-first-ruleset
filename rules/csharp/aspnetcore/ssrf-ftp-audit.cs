using System;

public class SsrfFtpAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-ftp-audit
        WebRequest.Create(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-ftp-audit
        WebRequest.Create("safe");
    }
}
