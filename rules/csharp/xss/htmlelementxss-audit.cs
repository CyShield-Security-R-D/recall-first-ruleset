using System;

public class HtmlelementxssAudit
{
    public void Bad(string taint)
    {
        System.Web.Mvc.HtmlHelper e = null;
        // ruleid: vygl.csharp.xss.htmlelementxss-audit
        e.Raw(taint);
    }

    public void Good()
    {
        System.Web.Mvc.HtmlHelper e = null;
        // ok: vygl.csharp.xss.htmlelementxss-audit
        e.Raw("safe");
    }
}
