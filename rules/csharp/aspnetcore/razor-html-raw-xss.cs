using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc;
using System.Web.Mvc;
using System.Web.UI;
using System.Web.UI.WebControls;
using Ganss.Xss;
using System.Net;
using System.Text.Encodings.Web;

namespace Vigil.Fixtures
{
    public class CommentRenderer
    {
        private readonly IHtmlHelper Html;
        private readonly HtmlSanitizer _sanitizer = new HtmlSanitizer();
        private TagBuilder _tb = new TagBuilder("div");
        private HtmlContentBuilder _hcb = new HtmlContentBuilder();

        public IHtmlContent RenderComment(HttpRequest request)
        {
            string comment = request.Query["comment"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw(comment);
        }

        public IHtmlContent RenderBio(HttpRequest request)
        {
            string bio = request.Form["bio"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return new HtmlString(bio);
        }

        public IHtmlContent RenderFromHeaders(HttpRequest request)
        {
            string referer = request.Headers["Referer"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return new Microsoft.AspNetCore.Html.HtmlString(referer);
        }

        public IHtmlContent RenderFromCookies(HttpRequest request)
        {
            string theme = request.Cookies["theme"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw(theme);
        }

        public IHtmlContent RenderFromRoute(HttpRequest request)
        {
            string slug = request.RouteValues["slug"]?.ToString();
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw(slug);
        }

        public IHtmlContent RenderFromPath(HttpRequest request)
        {
            string p = request.Path;
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw(p);
        }

        public IHtmlContent RenderLegacyMvcHtmlString(HttpRequest request)
        {
            string snippet = request.Form["snippet"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return MvcHtmlString.Create(snippet);
        }

        public void AppendHtmlToTagBuilder(HttpRequest request)
        {
            string content = request.Query["content"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            _tb.InnerHtml.AppendHtml(content);
        }

        public void AppendHtmlToContentBuilder(HttpRequest request)
        {
            string frag = request.Form["frag"];
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            _hcb.AppendHtml(frag);
        }

        public IHtmlContent RenderSafe(HttpRequest request)
        {
            string comment = request.Query["comment"];
            // ok: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw(_sanitizer.Sanitize(comment));
        }

        public IHtmlContent RenderEncoded(HttpRequest request)
        {
            string comment = request.Query["comment"];
            // ok: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw(WebUtility.HtmlEncode(comment));
        }

        public IHtmlContent RenderStatic()
        {
            // ok: vygl.csharp.aspnetcore.razor-html-raw-xss
            return Html.Raw("<b>Welcome</b>");
        }
    }

    // WebForms code-behind: a server control value ($CTRL.Text) flows into a raw
    // HTML sink. Anchored via `class $C : Page`.
    public class ProfilePage : Page
    {
        protected TextBox txtBio;

        public IHtmlContent RenderBioControl()
        {
            string bio = txtBio.Text;
            // ruleid: vygl.csharp.aspnetcore.razor-html-raw-xss
            return new HtmlString(bio);
        }
    }

    // Narrowing ok: a `.Text`-shaped member on a NON-control object in a plain
    // class (not a WebForms Page, no HttpRequest param). The old unanchored rule
    // would have flagged this; the anchored rule must not.
    public class BadgeFormatter
    {
        public IHtmlContent Format(Badge badge)
        {
            string t = badge.Text;
            // ok: vygl.csharp.aspnetcore.razor-html-raw-xss
            return new HtmlString(t);
        }
    }

    public class Badge
    {
        public string Text { get; set; }
    }
}
