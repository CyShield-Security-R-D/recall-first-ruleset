using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.Rendering;
using System.Net;
using System.Text.Encodings.Web;
using Ganss.Xss;

namespace Vigil.Fixtures.Razor
{
    public class SearchView
    {
        private readonly IHtmlHelper Html;
        private readonly HtmlSanitizer _sanitizer = new HtmlSanitizer();
        private TagBuilder _tb = new TagBuilder("div");
        private HtmlContentBuilder _hcb = new HtmlContentBuilder();

        public IHtmlContent Reflected(HttpRequest Request)
        {
            string q = Request.Query["q"];
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw("Results for: " + q);
        }

        public IHtmlContent FromForm(HttpRequest Request)
        {
            var name = Request.Form["name"];
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw(name);
        }

        public IHtmlContent FromHeaders(HttpRequest Request)
        {
            var raw = Request.Headers["X-Note"];
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw(raw);
        }

        public IHtmlContent FromCookies(HttpRequest Request)
        {
            var theme = Request.Cookies["theme"];
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw(theme);
        }

        public IHtmlContent FromRouteValues(HttpRequest Request)
        {
            var slug = Request.RouteValues["slug"]?.ToString();
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw(slug);
        }

        public IHtmlContent FromPath(HttpRequest Request)
        {
            string p = Request.Path;
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw(p);
        }

        public IHtmlContent LegacyQueryString(HttpRequest Request)
        {
            var qs = Request.QueryString.Value;
            // ruleid: vygl.csharp.razor.html-raw-xss
            return Html.Raw(qs);
        }

        public void TagBuilderAppendHtml(HttpRequest Request)
        {
            var content = Request.Query["content"];
            // ruleid: vygl.csharp.razor.html-raw-xss
            _tb.InnerHtml.AppendHtml(content);
        }

        public void HtmlContentBuilderAppendHtml(HttpRequest Request)
        {
            var frag = Request.Form["frag"];
            // ruleid: vygl.csharp.razor.html-raw-xss
            _hcb.AppendHtml(frag);
        }

        public IHtmlContent Sanitized(HttpRequest Request)
        {
            string q = Request.Query["q"];
            // ok: vygl.csharp.razor.html-raw-xss
            return Html.Raw(_sanitizer.Sanitize(q));
        }

        public IHtmlContent Encoded(HttpRequest Request)
        {
            string q = Request.Query["q"];
            // ok: vygl.csharp.razor.html-raw-xss
            return Html.Raw(WebUtility.HtmlEncode(q));
        }

        public IHtmlContent StaticMarkup()
        {
            // ok: vygl.csharp.razor.html-raw-xss
            return Html.Raw("<b>Welcome</b>");
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, outside any
    // controller/handler/page scope: the old unanchored rule flagged this; the
    // anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineRenderer
    {
        private readonly IHtmlHelper Html;

        public IHtmlContent RenderBag(ReportBag bag)
        {
            var q = bag.Query["q"];
            // ok: vygl.csharp.razor.html-raw-xss
            return Html.Raw(q);
        }
    }
}
