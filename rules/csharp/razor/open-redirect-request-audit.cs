using System;

public class OpenRedirectRequestAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.open-redirect-request-audit
        Redirect(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.open-redirect-request-audit
        Redirect("safe");
    }
}
