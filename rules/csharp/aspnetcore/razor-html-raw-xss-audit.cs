using System;

public class RazorHtmlRawXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss-audit
        Html.Raw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.razor-html-raw-xss-audit
        Html.Raw("safe");
    }
}
