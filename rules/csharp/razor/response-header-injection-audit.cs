using System;

public class ResponseHeaderInjectionAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.response-header-injection-audit
        resp.Headers.Add(taint, v);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.response-header-injection-audit
        resp.Headers.Add("safe", v);
    }
}
