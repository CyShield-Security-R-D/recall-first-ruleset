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

    // a value that is not a parameter is outside the audit premise
    public void Local()
    {
        string local = Environment.MachineName;
        System.Web.Mvc.HtmlHelper e = null;
        // ok: vygl.csharp.xss.htmlelementxss-audit
        e.Raw(local);
    }

    // a private helper fed from a request object: the caller's parameter is not a
    // tracked type, so the helper's own parameter is the only place the value shows
    public void ViaDto(System.Collections.Generic.KeyValuePair<int, string> dto)
    {
        Hidden(dto.Value);
    }

    private void Hidden(string hidden)
    {
        System.Web.Mvc.HtmlHelper e = null;
        // ruleid: vygl.csharp.xss.htmlelementxss-audit
        e.Raw(hidden);
    }
}

public static class HtmlelementxssAuditExtensions
{
    // a private extension method is reached through a receiver (`self.Reach(x)`), which
    // intrafile analysis does not follow: its parameter is caller-supplied
    private static void Reach(this object self, string taint)
    {
        System.Web.Mvc.HtmlHelper e = null;
        // ruleid: vygl.csharp.xss.htmlelementxss-audit
        e.Raw(taint);
    }
}
