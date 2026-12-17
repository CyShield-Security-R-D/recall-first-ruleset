using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.Rendering;
using Newtonsoft.Json;
using System.Text.Json;

namespace Vigil.Fixtures.Razor
{
    public class BootstrapDataView
    {
        private readonly IHtmlHelper Html;

        public IHtmlContent NewtonsoftJson(HttpRequest Request)
        {
            var profile = Request.Query["profile"];
            var json = JsonConvert.SerializeObject(profile);
            // ruleid: vygl.csharp.razor.raw-json-script-xss
            return Html.Raw("<script>window.profile = " + json + ";</script>");
        }

        public IHtmlContent SystemTextJson(HttpRequest Request)
        {
            var prefs = Request.Form["prefs"];
            var json = JsonSerializer.Serialize(prefs);
            // ruleid: vygl.csharp.razor.raw-json-script-xss
            return Html.Raw(json);
        }

        public IHtmlContent SafeStaticJson()
        {
            var json = JsonConvert.SerializeObject(new { mode = "dark" });
            // ok: vygl.csharp.razor.raw-json-script-xss
            return Html.Raw(json);
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose param is not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineBootstrap
    {
        private readonly IHtmlHelper Html;

        public IHtmlContent Render(ReportBag bag)
        {
            var json = JsonConvert.SerializeObject(bag.Query["profile"]);
            // ok: vygl.csharp.razor.raw-json-script-xss
            return Html.Raw("<script>window.profile = " + json + ";</script>");
        }
    }
}
