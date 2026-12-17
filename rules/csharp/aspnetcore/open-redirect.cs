using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class AccountController : Controller
    {
        public IActionResult LoginCallback(HttpRequest request)
        {
            string returnUrl = request.Query["returnUrl"];

            // ruleid: vygl.csharp.aspnetcore.open-redirect
            return Redirect(returnUrl);
        }

        public IActionResult LogoutCallback(HttpRequest request)
        {
            string next = request.Query["next"];

            // ruleid: vygl.csharp.aspnetcore.open-redirect
            return RedirectPermanent(next);
        }

        public IActionResult SafeRedirect(HttpRequest request)
        {
            string returnUrl = request.Query["returnUrl"];

            if (Url.IsLocalUrl(returnUrl))
            {
                // ok: vygl.csharp.aspnetcore.open-redirect
                return Redirect(returnUrl);
            }

            // ok: vygl.csharp.aspnetcore.open-redirect
            return Redirect("/home");
        }
    }
}
