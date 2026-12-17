using System;

public class HtmlRawXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.html-raw-xss-audit
        Html.Raw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.html-raw-xss-audit
        Html.Raw("safe");
    }
}
