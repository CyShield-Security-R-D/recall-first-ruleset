using System;

public class ViewbagHtmlRawXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.viewbag-html-raw-xss-audit
        Html.Raw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.viewbag-html-raw-xss-audit
        Html.Raw("safe");
    }
}
