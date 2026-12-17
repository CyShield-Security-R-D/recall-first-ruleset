using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.TagHelpers;
using System.Web.Mvc;

namespace Vigil.Fixtures.Razor
{
    public class WidgetRenderer
    {
        private TagBuilder _tb = new TagBuilder("div");
        private HtmlContentBuilder _hcb = new HtmlContentBuilder();

        public HtmlString RenderCore(HttpRequest Request)
        {
            string body = Request.Query["body"];
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            return new HtmlString(body);
        }

        public MvcHtmlString RenderLegacy(HttpRequest Request)
        {
            var snippet = Request.Form["snippet"];
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            return new MvcHtmlString(snippet);
        }

        public MvcHtmlString RenderViaCreate(HttpRequest Request)
        {
            var html = Request.Headers["X-Html"];
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            return MvcHtmlString.Create(html);
        }

        public Microsoft.AspNetCore.Html.HtmlString RenderFullyQualified(HttpRequest Request)
        {
            var q = Request.Query["q"];
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            return new Microsoft.AspNetCore.Html.HtmlString(q);
        }

        public void AppendTagBuilderHtml(HttpRequest Request)
        {
            var content = Request.Form["content"];
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            _tb.InnerHtml.AppendHtml(content);
        }

        public void AppendHtmlContentBuilder(HttpRequest Request)
        {
            var frag = Request.Cookies["frag"];
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            _hcb.AppendHtml(frag);
        }

        public HtmlString RenderFromRoute(HttpRequest Request)
        {
            var slug = Request.RouteValues["slug"]?.ToString();
            // ruleid: vygl.csharp.razor.htmlstring-constructor-xss
            return new HtmlString(slug);
        }

        public HtmlString RenderConstant()
        {
            // ok: vygl.csharp.razor.htmlstring-constructor-xss
            return new HtmlString("<hr/>");
        }

        public MvcHtmlString RenderConstantCreate()
        {
            // ok: vygl.csharp.razor.htmlstring-constructor-xss
            return MvcHtmlString.Create("<b>static</b>");
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose param is not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineWidget
    {
        public HtmlString RenderBag(ReportBag bag)
        {
            var body = bag.Query["body"];
            // ok: vygl.csharp.razor.htmlstring-constructor-xss
            return new HtmlString(body);
        }
    }
}
