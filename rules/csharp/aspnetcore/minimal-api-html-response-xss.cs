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
}
