using System;

public class WriteliteralOutputXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.writeliteral-output-xss-audit
        w.WriteLiteral(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.writeliteral-output-xss-audit
        w.WriteLiteral("safe");
    }
}
