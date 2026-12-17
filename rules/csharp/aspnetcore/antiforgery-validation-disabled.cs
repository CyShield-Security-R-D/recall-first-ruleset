using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class PaymentController : Controller
    {
        // ruleid: vygl.csharp.aspnetcore.antiforgery-validation-disabled
        [IgnoreAntiforgeryToken]
        [HttpPost]
        public IActionResult Transfer(decimal amount)
        {
            return Ok();
        }

        // ok: vygl.csharp.aspnetcore.antiforgery-validation-disabled
        [ValidateAntiForgeryToken]
        [HttpPost]
        public IActionResult Refund(decimal amount)
        {
            return Ok();
        }
    }

    public static class AntiforgerySetup
    {
        public static void Configure(AntiforgeryOptions options)
        {
            // ruleid: vygl.csharp.aspnetcore.antiforgery-validation-disabled
            options.Cookie.SecurePolicy = CookieSecurePolicy.None;
        }

        public static void Safe(AntiforgeryOptions options)
        {
            // ok: vygl.csharp.aspnetcore.antiforgery-validation-disabled
            options.Cookie.SecurePolicy = CookieSecurePolicy.Always;
        }
    }
}
