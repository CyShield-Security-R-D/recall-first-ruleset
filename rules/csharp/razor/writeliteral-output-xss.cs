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

    // Receiver binding: only the page output / HTTP response writers are HTML sinks.
    public class ReceiverBinding
    {
        public void Emit(HttpRequest request, HttpContext httpContext, System.IO.StreamWriter logWriter, System.IO.Stream targetOutput)
        {
            string note = request.Query["note"];
            // ruleid: vygl.csharp.razor.writeliteral-output-xss
            httpContext.Response.Write(note);
            // Writing request data to a log file or a binary stream is not HTML output.
            // ok: vygl.csharp.razor.writeliteral-output-xss
            logWriter.Write(note);
            byte[] bytes = System.Text.Encoding.UTF8.GetBytes(note);
            // ok: vygl.csharp.razor.writeliteral-output-xss
            targetOutput.Write(bytes, 0, bytes.Length);
        }
    }
}

// ── review: response objects the first receiver-name binding did not recognise
public class ReviewResponseReceivers
{
    public async Task TypedParameter(HttpRequest request, HttpResponse http)
    {
        string v = request.Query["v"];
        // ruleid: vygl.csharp.razor.writeliteral-output-xss
        await http.WriteAsync("<b>" + v + "</b>");
    }

    public async Task BodyStream(HttpRequest request, HttpContext context)
    {
        string v = request.Query["v"];
        // ruleid: vygl.csharp.razor.writeliteral-output-xss
        await context.Response.Body.WriteAsync(Encoding.UTF8.GetBytes("<b>" + v + "</b>"));
    }

    public async Task LocalAlias(HttpRequest request, HttpContext context)
    {
        string v = request.Query["v"];
        var r = context.Response;
        // ruleid: vygl.csharp.razor.writeliteral-output-xss
        await r.WriteAsync("<i>" + v + "</i>");
    }

    public async Task NotAResponse(HttpRequest request, Stream archive, AuditTrail audit)
    {
        string v = request.Query["v"];
        // ok: vygl.csharp.razor.writeliteral-output-xss
        await archive.WriteAsync(Encoding.UTF8.GetBytes(v));
        // ok: vygl.csharp.razor.writeliteral-output-xss
        audit.Write(v);
    }
}

// custom IHtmlContent: the TextWriter handed to WriteTo is the page output
public class ReviewRawHtmlContent
{
    public void WriteTo(TextWriter writer, HttpRequest request)
    {
        string v = request.Query["v"];
        // ruleid: vygl.csharp.razor.writeliteral-output-xss
        writer.Write(v);
    }
}
