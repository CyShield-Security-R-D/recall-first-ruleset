using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.Rendering;
using System.Net;

namespace Vigil.Fixtures.Razor
{
    public class BannerView
    {
        private readonly IHtmlHelper Html;

        public IHtmlContent Greeting(HttpRequest Request)
        {
            var name = Request.Query["name"];
            // ruleid: vygl.csharp.razor.interpolated-raw-xss
            return Html.Raw($"<h1>Hello {name}</h1>");
        }

        public IHtmlContent Card(HttpRequest Request)
        {
            var title = Request.Form["title"];
            // ruleid: vygl.csharp.razor.interpolated-raw-xss
            return new HtmlString($"<div class='card'>{title}</div>");
        }

        public IHtmlContent SafeGreeting(HttpRequest Request)
        {
            var name = Request.Query["name"];
            var enc = WebUtility.HtmlEncode(name);
            // ok: vygl.csharp.razor.interpolated-raw-xss
            return Html.Raw($"<h1>Hello {enc}</h1>");
        }

        public IHtmlContent SafeStatic()
        {
            var version = "1.0";
            // ok: vygl.csharp.razor.interpolated-raw-xss
            return Html.Raw($"<footer>v{version}</footer>");
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose param is not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineBanner
    {
        private readonly IHtmlHelper Html;

        public IHtmlContent Greeting(ReportBag bag)
        {
            var name = bag.Query["name"];
            // ok: vygl.csharp.razor.interpolated-raw-xss
            return Html.Raw($"<h1>Hello {name}</h1>");
        }
    }
}
