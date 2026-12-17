using System;

public class MinimalApiHtmlResponseXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss-audit
        Results.Content(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss-audit
        Results.Content("safe");
    }
}
