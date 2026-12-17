using Microsoft.AspNetCore.Mvc.Rendering;
using System.Text.Encodings.Web;

namespace Vigil.Fixtures.Razor
{
    public class LinkTagHelper
    {
        public TagBuilder BuildLink(HttpRequest Request)
        {
            var url = Request.Query["url"];
            var tb = new TagBuilder("a");
            // ruleid: vygl.csharp.razor.attribute-context-xss
            tb.MergeAttribute("href", url);
            return tb;
        }

        public TagBuilder BuildTitle(HttpRequest Request)
        {
            var title = Request.Form["title"];
            var tb = new TagBuilder("span");
            // ruleid: vygl.csharp.razor.attribute-context-xss
            tb.Attributes["data-title"] = title;
            return tb;
        }

        public TagBuilder BuildAlt(HttpRequest Request)
        {
            var alt = Request.Headers["X-Alt"];
            var tb = new TagBuilder("img");
            // ruleid: vygl.csharp.razor.attribute-context-xss
            tb.Attributes.Add("alt", alt);
            return tb;
        }

        public TagBuilder BuildSafe(HttpRequest Request)
        {
            var url = Request.Query["url"];
            var tb = new TagBuilder("a");
            // ok: vygl.csharp.razor.attribute-context-xss
            tb.MergeAttribute("href", HtmlEncoder.Default.Encode(url));
            return tb;
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose param is not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineLinkBuilder
    {
        public TagBuilder BuildFromBag(ReportBag bag)
        {
            var url = bag.Query["url"];
            var tb = new TagBuilder("a");
            // ok: vygl.csharp.razor.attribute-context-xss
            tb.MergeAttribute("href", url);
            return tb;
        }
    }
}
