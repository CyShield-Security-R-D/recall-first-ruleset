namespace Vigil.Fixtures.Razor
{
    public class HeaderController
    {
        public void SetLanguage(HttpRequest Request, HttpResponse Response)
        {
            var lang = Request.Query["lang"];
            // ruleid: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("Content-Language", lang);
        }

        public void AppendCustom(HttpRequest Request, HttpResponse Response)
        {
            var tag = Request.Form["tag"];
            // ruleid: vygl.csharp.razor.response-header-injection
            Response.AppendHeader("X-Tag", tag);
        }

        public void SetCookie(HttpRequest Request, HttpResponse Response)
        {
            var pref = Request.Query["pref"];
            // ruleid: vygl.csharp.razor.response-header-injection
            Response.Cookies.Append("pref", pref);
        }

        public void SafeStrip(HttpRequest Request, HttpResponse Response)
        {
            var lang = Request.Query["lang"].Replace("\r\n", "");
            // ok: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("Content-Language", lang);
        }

        public void SafeStatic(HttpResponse Response)
        {
            // ok: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("X-Frame-Options", "DENY");
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose params are not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineHeaderWriter
    {
        public void SetLanguage(ReportBag bag, HttpResponse Response)
        {
            var lang = bag.Query["lang"];
            // ok: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("Content-Language", lang);
        }
    }
}
