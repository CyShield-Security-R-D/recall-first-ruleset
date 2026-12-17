using System;
using System.Security.Claims;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures.TrustBound
{
    public class SessionController : ControllerBase
    {
        // SetString — raw query string
        public IActionResult StoreRole(HttpRequest request)
        {
            string role = request.Query["role"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            HttpContext.Session.SetString("UserRole", role);
            return Ok();
        }

        // SetString — form field
        public IActionResult StoreUserId()
        {
            string uid = Request.Form["userId"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            HttpContext.Session.SetString("UserId", uid);
            return Ok();
        }

        // SetString — request header
        public IActionResult StoreFromHeader(HttpRequest req)
        {
            string tenant = req.Headers["X-Tenant"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            req.HttpContext.Session.SetString("tenant", tenant);
            return Ok();
        }

        // SetString — cookie
        public IActionResult StoreFromCookie(HttpRequest req)
        {
            string pref = req.Cookies["UserPref"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            req.HttpContext.Session.SetString("Pref", pref);
            return Ok();
        }

        // SetInt32 — no TryParse guard, taint flows through int.Parse
        public IActionResult StorePage(HttpRequest request)
        {
            string pageStr = request.Query["page"];
            int page = int.Parse(pageStr);
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            HttpContext.Session.SetInt32("CurrentPage", page);
            return Ok();
        }

        // Set(byte[]) — raw query to byte array
        public IActionResult StoreBlob(HttpRequest request)
        {
            string raw = request.Query["data"];
            byte[] payload = System.Text.Encoding.UTF8.GetBytes(raw);
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            HttpContext.Session.Set("RawBlob", payload);
            return Ok();
        }

        // context.Session (middleware style)
        public void MiddlewareWrite(HttpContext context)
        {
            string lang = context.Request.Query["lang"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            context.Session.SetString("Language", lang);
        }

        // $CTX.Session variant
        public void CtxSessionWrite(HttpContext ctx)
        {
            string q = ctx.Request.Query["q"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            ctx.Session.SetString("LastQuery", q);
        }

        // -----------------------------------------------------------------------
        // Safe variants — should NOT fire
        // -----------------------------------------------------------------------

        // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
        public IActionResult SafeTryParseBeforeStore(HttpRequest request)
        {
            string pageStr = request.Query["page"];
            if (int.TryParse(pageStr, out int page) && page >= 1 && page <= 100)
            {
                HttpContext.Session.SetInt32("CurrentPage", page);
            }
            return Ok();
        }

        // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
        public IActionResult SafeStoreFromPrincipal()
        {
            // Server-derived value from authenticated principal
            string userId = User.FindFirstValue(ClaimTypes.NameIdentifier);
            HttpContext.Session.SetString("UserId", userId);
            return Ok();
        }

        // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
        public IActionResult SafeConstantWrite()
        {
            HttpContext.Session.SetString("AppVersion", "1.0.0");
            return Ok();
        }
    }

    public class SessionReceiverBinding
    {
        public void Store(HttpRequest request, ISession state, IFeatureFlags flags)
        {
            string v = request.Query["x"];
            byte[] raw = System.Text.Encoding.UTF8.GetBytes(v);
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            state.Set("k", raw);
            var userSession = state;
            // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            userSession.Set("k", raw);
            // `.Set(...)` on something that is not the session
            // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            flags.Set("k", v);
            var seen = new System.Collections.Generic.HashSet<string>();
            // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            seen.Add(v);
        }
    }

    // A source-shaped `.Query[...]` read on a NON-request object, in a plain class
    // whose params are neither HttpRequest nor HttpContext and which is not a
    // controller/page: the old unanchored $REQ.Query[...] source matched here; the
    // anchored rule must not, even though the value reaches an ISession sink.
    public class OfflineReq
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineJob
    {
        public void Run(OfflineReq r, ISession sess)
        {
            string v = r.Query["x"];
            // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
            sess.SetString("k", v);
        }
    }
}

// ── review: session reached through a local alias ───────────────────────────
public class ReviewSessionAlias
{
    public void Alias(HttpRequest request, HttpContext context)
    {
        string v = request.Query["role"];
        var s = context.Session;
        // ruleid: vygl.csharp.trustbound.session-trustboundary-aspnetcore
        s.Set("role", Encoding.UTF8.GetBytes(v));
    }

    public void AliasOfSomethingElse(HttpRequest request, FeatureFlags flags)
    {
        string v = request.Query["role"];
        var s = flags;
        // ok: vygl.csharp.trustbound.session-trustboundary-aspnetcore
        s.Set("role", Encoding.UTF8.GetBytes(v));
    }
}
