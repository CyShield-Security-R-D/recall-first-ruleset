using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.Rendering;

namespace Vigil.Fixtures.Razor
{
    public class ProfileController : Controller
    {
        public IHtmlContent ShowBio(HttpRequest Request)
        {
            ViewBag.Bio = Request.Query["bio"];
            string bio = ViewBag.Bio;
            // ruleid: vygl.csharp.razor.viewbag-html-raw-xss
            return Html.Raw(bio);
        }

        public IHtmlContent ShowNote(HttpRequest Request)
        {
            ViewData["note"] = Request.Form["note"];
            string note = (string)ViewData["note"];
            // ruleid: vygl.csharp.razor.viewbag-html-raw-xss
            return Html.Raw(note);
        }

        public IHtmlContent Flash(HttpRequest Request)
        {
            TempData["msg"] = Request.Headers["X-Msg"];
            string msg = (string)TempData["msg"];
            // ruleid: vygl.csharp.razor.viewbag-html-raw-xss
            return Html.Raw(msg);
        }

        public IHtmlContent SafeStatic()
        {
            ViewBag.Title = "Dashboard";
            string title = ViewBag.Title;
            // ok: vygl.csharp.razor.viewbag-html-raw-xss
            return Html.Raw(title);
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose param is not HttpRequest/HttpContext and whose class is
    // not a Controller: the old unanchored rule flagged this; anchored must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineProfileView
    {
        private readonly IHtmlHelper Html;

        public IHtmlContent ShowBio(ReportBag bag)
        {
            string bio = bag.Query["bio"];
            // ok: vygl.csharp.razor.viewbag-html-raw-xss
            return Html.Raw(bio);
        }
    }
}
