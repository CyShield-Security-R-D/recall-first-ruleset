using System;

public class SsrfSmtpclientAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.ssrf-smtpclient-audit
        new SmtpClient(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.ssrf-smtpclient-audit
        new SmtpClient("safe");
    }
}
