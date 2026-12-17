using System;
using System.Security.Claims;
using System.Web;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Microsoft.Extensions.Caching.Memory;

namespace Vigil.Fixtures.TrustBound
{
    public class TrustedStoreController : ControllerBase
    {
        private readonly IMemoryCache _cache;
        public TrustedStoreController(IMemoryCache cache) { _cache = cache; }

        // --- HttpContext.Items ---

        public IActionResult StoreInItems(HttpRequest request)
        {
            string tenantId = request.Query["tenantId"];
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            HttpContext.Items["TenantId"] = tenantId;
            return Ok();
        }

        public void MiddlewareItemsWrite(HttpContext ctx)
        {
            string flag = ctx.Request.Query["flag"];
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            ctx.Items["FeatureFlag"] = flag;
        }

        // --- IMemoryCache.Set ---

        public IActionResult CacheRawInput(HttpRequest request)
        {
            string key = "user_pref";
            string val = request.Query["pref"];
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            _cache.Set(key, val);
            return Ok();
        }

        // --- TempData ---

        public IActionResult StoreTempData(HttpRequest request)
        {
            string msg = request.Query["msg"];
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            TempData["StatusMessage"] = msg;
            return RedirectToAction("Index");
        }

        // --- ClaimsIdentity.AddClaim — injecting raw request value into identity ---

        public IActionResult AddRawClaim(HttpRequest request)
        {
            string role = request.Query["role"];
            var identity = new ClaimsIdentity();
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            identity.AddClaim(new Claim(ClaimTypes.Role, role));
            return Ok();
        }

        public IActionResult StoreHeaderInItems(HttpContext ctx)
        {
            string xff = ctx.Request.Headers["X-Forwarded-For"];
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            ctx.Items["ClientIP"] = xff;
            return Ok();
        }

        // -----------------------------------------------------------------------
        // Safe variants — should NOT fire
        // -----------------------------------------------------------------------

        // ok: vygl.csharp.trustbound.trusted-store-trustboundary
        public IActionResult SafeConstantInItems()
        {
            HttpContext.Items["RequestId"] = Guid.NewGuid().ToString();
            return Ok();
        }

        // ok: vygl.csharp.trustbound.trusted-store-trustboundary
        public IActionResult SafePrincipalClaim()
        {
            string userId = User.FindFirstValue(ClaimTypes.NameIdentifier);
            var identity = new ClaimsIdentity();
            identity.AddClaim(new Claim("sub", userId));
            return Ok();
        }

        // ok: vygl.csharp.trustbound.trusted-store-trustboundary
        public IActionResult SafeValidatedCache(HttpRequest request)
        {
            string pageStr = request.Query["page"];
            if (int.TryParse(pageStr, out int page))
            {
                _cache.Set("page", page);
            }
            return Ok();
        }
    }

    public class AppStateHandler : IHttpHandler
    {
        public void ProcessRequest(HttpContext context)
        {
            string cfg = context.Request.QueryString["cfg"];
            // ruleid: vygl.csharp.trustbound.trusted-store-trustboundary
            context.Application["Config"] = cfg;
        }

        // ok: vygl.csharp.trustbound.trusted-store-trustboundary
        public void SafeConstantAppState(HttpContext context)
        {
            context.Application["Version"] = "2.0";
        }

        public bool IsReusable => false;
    }

    // Writing headers on an OUTGOING HttpRequestMessage inside a plain service (no
    // HttpRequest/HttpContext param, not a controller). The old rule's over-broad
    // `$REQ.Headers.$M(...)` source degenerated onto this outbound `.Headers.Add(...)`
    // and self-matched the `$CACHE.Add(...)`/`$APP.Add(...)` sink — the exact eShop
    // false positive. The anchored rule must not fire.
    public class OutboundSender
    {
        public void Send(System.Net.Http.HttpRequestMessage requestMessage, string requestId)
        {
            // ok: vygl.csharp.trustbound.trusted-store-trustboundary
            requestMessage.Headers.Add("x-requestid", requestId);
        }
    }
}
