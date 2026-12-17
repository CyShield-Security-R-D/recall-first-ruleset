using System;
using System.Web;
using System.Web.UI;
using System.Web.UI.WebControls;

namespace Vigil.Fixtures.TrustBound
{
    // -----------------------------------------------------------------------
    // System.Web / WebForms session trust-boundary fixtures
    // -----------------------------------------------------------------------

    public class LoginPage : Page
    {
        protected TextBox UsernameBox;

        // Session["key"] = value — WebForms postback TextBox
        public void Page_Load(object sender, EventArgs e)
        {
            if (!IsPostBack) return;
            string uname = UsernameBox.Text;
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            Session["Username"] = uname;
        }
    }

    public class AccountHandler : IHttpHandler
    {
        public void ProcessRequest(HttpContext context)
        {
            // Session["key"] = Request.QueryString[...] — direct
            string role = context.Request.QueryString["role"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            context.Session["UserRole"] = role;
        }

        // Session.Add variant
        public void AddPreference(HttpContext context)
        {
            string theme = context.Request.Form["theme"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            context.Session.Add("Theme", theme);
        }

        // HttpContext.Current.Session
        public static void SetCurrentUserRole()
        {
            string r = HttpContext.Current.Request.QueryString["role"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            HttpContext.Current.Session["Role"] = r;
        }

        // Request["key"] shorthand
        public void StoreFromShorthand(HttpContext context)
        {
            string lang = context.Request["lang"];
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            context.Session["Language"] = lang;
        }

        // Request.Cookies
        public void StoreFromCookie(HttpContext context)
        {
            string tz = context.Request.Cookies["timezone"].Value;
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            context.Session["TimeZone"] = tz;
        }

        // -----------------------------------------------------------------------
        // Safe variants — should NOT fire
        // -----------------------------------------------------------------------

        // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
        public void SafeTryParseBeforeStore(HttpContext context)
        {
            string pageStr = context.Request.QueryString["page"];
            if (int.TryParse(pageStr, out int page))
            {
                context.Session["Page"] = page;
            }
        }

        // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
        public void SafeConstant(HttpContext context)
        {
            context.Session["AppName"] = "MyApp";
        }

        public bool IsReusable => false;
    }

    public class ReceiverBindingHandler : IHttpHandler
    {
        public void ProcessRequest(HttpContext context)
        {
            string theme = context.Request.QueryString["theme"];
            HttpSessionState state = context.Session;
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            state["Theme"] = theme;
            var userSession = context.Session;
            // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
            userSession.Add("Theme", theme);

            // Ordinary collections are not the session, even with request data.
            var items = new System.Collections.Generic.List<string>();
            // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
            items.Add(theme);
            var map = new System.Collections.Generic.Dictionary<string, string>();
            // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
            map["theme"] = theme;
            // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
            context.Items["theme"] = theme;
        }

        public bool IsReusable => false;
    }

    // A background relay (NOT a WebForms Page / Control, NOT a Controller): a bare
    // `.Value` on a claim flowing into a session-shaped `.Add(...)`. The old
    // unanchored `$CTL.Value` + `$SESSION.Add(...)` matched this; the anchored rule
    // (control postback values only inside a WebForms Page/UserControl) must not.
    public class ClaimRelay
    {
        private readonly System.Collections.Generic.Dictionary<string, object> _bag
            = new System.Collections.Generic.Dictionary<string, object>();

        public void Relay(System.Security.Claims.Claim claim)
        {
            string v = claim.Value;
            // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
            _bag.Add("name", v);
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
        // ruleid: vygl.csharp.trustbound.session-trustboundary-systemweb
        s["role"] = v;
    }

    public void AliasOfSomethingElse(HttpRequest request, Dictionary<string, string> lookup)
    {
        string v = request.Query["role"];
        var s = lookup;
        // ok: vygl.csharp.trustbound.session-trustboundary-systemweb
        s["role"] = v;
    }
}
