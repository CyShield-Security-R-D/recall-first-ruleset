using System;

public class WebformsLiteralInnerhtmlXssAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.xss.webforms-literal-innerhtml-xss-audit
        page.RegisterStartupScript(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.xss.webforms-literal-innerhtml-xss-audit
        page.RegisterStartupScript("safe");
    }
}
