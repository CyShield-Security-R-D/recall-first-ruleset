using System;

public class RawJsonScriptXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.raw-json-script-xss-audit
        Html.Raw(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.raw-json-script-xss-audit
        Html.Raw("safe");
    }
}
