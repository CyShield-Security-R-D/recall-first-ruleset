using System;

public class OpenRedirectAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.open-redirect-audit
        Redirect(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.open-redirect-audit
        Redirect("safe");
    }
}
