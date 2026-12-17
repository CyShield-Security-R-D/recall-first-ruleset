using System;

public class AttributeContextXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.razor.attribute-context-xss-audit
        tb.MergeAttribute(taint, v);
    }

    public void Good()
    {
        // ok: vygl.csharp.razor.attribute-context-xss-audit
        tb.MergeAttribute("safe", v);
    }
}
