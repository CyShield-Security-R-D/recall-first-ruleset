using System;

public class BlazorMarkupstringXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.blazor-markupstring-xss-audit
        new MarkupString(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.blazor-markupstring-xss-audit
        new MarkupString("safe");
    }
}
