using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using System.Net;
using System.Text.Encodings.Web;
using System.Collections.Generic;

namespace Vigil.Fixtures.AspNetCore
{
    public class HtmlResponseController : Controller
    {
        // Minimal API: Results.Content with text/html
        public static IResult MinimalApiHtmlResponse(HttpRequest request)
        {
            string q = request.Query["q"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Results.Content("<h1>" + q + "</h1>", "text/html");
        }

        // Controller: Content(..., "text/html")
        public IActionResult RenderHtml(HttpRequest request)
        {
            string name = request.Query["name"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Content("<p>Hello " + name + "</p>", "text/html");
        }

        // ContentResult with text/html content type
        public IActionResult ContentResultSink(HttpRequest request)
        {
            string msg = request.Form["msg"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Content(msg, "text/html", System.Text.Encoding.UTF8);
        }

        // HttpResponse.WriteAsync — raw body write
        public async Task WriteAsyncSink(HttpRequest request, HttpResponse response)
        {
            string note = request.Query["note"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            await response.WriteAsync("<div>" + note + "</div>");
        }

        // HttpResponse.Write (legacy)
        public void LegacyResponseWrite(HttpResponse response)
        {
            string param = Request.QueryString["p"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            response.Write("<span>" + param + "</span>");
        }

        // From cookies
        public static IResult FromCookies(HttpRequest request)
        {
            string theme = request.Cookies["theme"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Results.Content("<div class=" + theme + ">", "text/html");
        }

        // Safe: encoded before use
        public IActionResult RenderHtmlSafe(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Content("<p>Hello " + HtmlEncoder.Default.Encode(name) + "</p>", "text/html");
        }

        // Safe: WebUtility.HtmlEncode sanitizer
        public IActionResult RenderHtmlWebUtility(HttpRequest request)
        {
            string name = request.Query["name"];
            // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Content("<p>Hello " + WebUtility.HtmlEncode(name) + "</p>", "text/html");
        }

        // Safe: constant content
        public static IResult StaticContent()
        {
            // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Results.Content("<h1>Welcome</h1>", "text/html");
        }
    }

    // Narrowing ok: a `.Query[...]`-shaped member on a NON-request object, in a
    // plain class whose method params are not HttpRequest/HttpContext. The old
    // unanchored rule would have flagged this; the anchored rule must not.
    public class NotAWebHandler
    {
        public IResult RenderFromBag(RequestBag bag)
        {
            string q = bag.Query["q"];
            // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            return Results.Content("<h1>" + q + "</h1>", "text/html");
        }
    }

    public class RequestBag
    {
        public Dictionary<string, string> Query { get; set; }
    }

    // Receiver binding: only the HTTP response is an HTML sink.
    public class ReceiverBinding
    {
        public async Task Emit(HttpRequest request, HttpContext httpContext, System.IO.StreamWriter logWriter, System.IO.Stream archive)
        {
            string note = request.Query["note"];
            // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            await httpContext.Response.WriteAsync("<p>" + note + "</p>");
            // Writing request data to a log file or a binary stream is not an HTML response.
            // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            await logWriter.WriteAsync(note);
            byte[] bytes = System.Text.Encoding.UTF8.GetBytes(note);
            // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
            archive.Write(bytes, 0, bytes.Length);
        }
    }
}

// ── review: response objects the first receiver-name binding did not recognise
public class ReviewResponseReceivers
{
    public async Task TypedParameter(HttpRequest request, HttpResponse http)
    {
        string v = request.Query["v"];
        // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
        await http.WriteAsync("<b>" + v + "</b>");
    }

    public async Task BodyStream(HttpRequest request, HttpContext context)
    {
        string v = request.Query["v"];
        // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
        await context.Response.Body.WriteAsync(Encoding.UTF8.GetBytes("<b>" + v + "</b>"));
    }

    public async Task LocalAlias(HttpRequest request, HttpContext context)
    {
        string v = request.Query["v"];
        var r = context.Response;
        // ruleid: vygl.csharp.aspnetcore.minimal-api-html-response-xss
        await r.WriteAsync("<i>" + v + "</i>");
    }

    public async Task NotAResponse(HttpRequest request, Stream archive, AuditTrail audit)
    {
        string v = request.Query["v"];
        // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
        await archive.WriteAsync(Encoding.UTF8.GetBytes(v));
        // ok: vygl.csharp.aspnetcore.minimal-api-html-response-xss
        audit.Write(v);
    }
}
