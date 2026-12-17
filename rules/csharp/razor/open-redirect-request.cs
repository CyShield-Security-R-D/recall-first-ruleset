using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures.Razor
{
    public class AccountController : Controller
    {
        public IActionResult LoginCallback(HttpRequest Request)
        {
            string returnUrl = Request.Query["returnUrl"];
            // ruleid: vygl.csharp.razor.open-redirect-request
            return Redirect(returnUrl);
        }

        public IActionResult LegacyRedirect(HttpResponse Response)
        {
            var dest = Request.QueryString["dest"];
            // ruleid: vygl.csharp.razor.open-redirect-request
            Response.Redirect(dest);
            return null;
        }

        public IActionResult PermanentMove(HttpRequest Request)
        {
            var target = Request.Form["target"];
            // ruleid: vygl.csharp.razor.open-redirect-request
            return RedirectPermanent(target);
        }

        public IActionResult SafeLocal(HttpRequest Request)
        {
            string returnUrl = Request.Query["returnUrl"];
            if (Url.IsLocalUrl(returnUrl))
            {
                // ok: vygl.csharp.razor.open-redirect-request
                return Redirect(returnUrl);
            }
            return Redirect("/");
        }

        public IActionResult SafeConstant()
        {
            // ok: vygl.csharp.razor.open-redirect-request
            return Redirect("/home");
        }

        private dynamic Request;
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose params are not HttpRequest/HttpContext and whose class
    // is not a Controller: the old unanchored rule flagged this; anchored must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineRedirector
    {
        public void Go(ReportBag bag, HttpResponse Response)
        {
            var target = bag.Query["url"];
            // ok: vygl.csharp.razor.open-redirect-request
            Response.Redirect(target);
        }
    }
}
