using System.IO;
using System.Text.Encodings.Web;

namespace Vigil.Fixtures.Razor
{
    public class InlineScriptView
    {
        public void EmitConfig(HttpRequest Request, TextWriter Output)
        {
            var user = Request.Query["user"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            Output.WriteLiteral("<script>var u='" + user + "';</script>");
        }

        public void EmitForm(HttpRequest Request, TextWriter Output)
        {
            var name = Request.Form["name"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            Output.Write(name);
        }

        public void EmitLegacy(HttpResponse Response)
        {
            var note = Request.QueryString["note"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            Response.Write(note);
        }

        public async void EmitAsync(HttpRequest Request, HttpResponse Response)
        {
            var note = Request.Query["note"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            await Response.WriteAsync(note);
        }

        public void EmitOutputWrite(HttpRequest Request, HttpResponse Response)
        {
            var q = Request.QueryString["q"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            Response.Output.Write(q);
        }

        public void EmitFromCookies(HttpRequest Request, TextWriter Output)
        {
            var theme = Request.Cookies["theme"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            Output.Write(theme);
        }

        public void EmitSafe(HttpRequest Request, TextWriter Output)
        {
            var user = Request.Query["user"];
            // ok: vygl.csharp.razor.writeliteral-output-xss
            Output.Write(JavaScriptEncoder.Default.Encode(user));
        }

        public void EmitStatic(TextWriter Output)
        {
            // ok: vygl.csharp.razor.writeliteral-output-xss
            Output.WriteLiteral("<hr/>");
        }

        private dynamic Request;
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose params are not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineWriter
    {
        public void Emit(ReportBag bag, TextWriter Output)
        {
            var user = bag.Query["user"];
            // ok: vygl.csharp.razor.writeliteral-output-xss
            Output.Write(user);
        }
    }
}
