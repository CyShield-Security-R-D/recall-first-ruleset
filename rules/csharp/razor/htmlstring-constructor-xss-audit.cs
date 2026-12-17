using System;

public class HtmlstringConstructorXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.htmlstring-constructor-xss-audit
        new HtmlString(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.htmlstring-constructor-xss-audit
        new HtmlString("safe");
    }
}
