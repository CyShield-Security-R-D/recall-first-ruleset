using System;

public class ModelPropertyHtmlRawXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.model-property-html-raw-xss-audit
        Html.Raw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.model-property-html-raw-xss-audit
        Html.Raw("safe");
    }
}
