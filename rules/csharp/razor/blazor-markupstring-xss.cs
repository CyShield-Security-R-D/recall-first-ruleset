using Microsoft.AspNetCore.Components;
using Microsoft.JSInterop;
using Ganss.Xss;

namespace Vigil.Fixtures.Razor
{
    public class CommentComponent
    {
        private readonly HtmlSanitizer _sanitizer = new HtmlSanitizer();
        private readonly IJSRuntime _js;

        public MarkupString RenderFromRequest(HttpRequest Request)
        {
            var html = Request.Query["html"];
            // ruleid: vygl.csharp.razor.blazor-markupstring-xss
            return new MarkupString(html);
        }

        public MarkupString RenderCast(string content)
        {
            // ruleid: vygl.csharp.razor.blazor-markupstring-xss
            return (MarkupString)content;
        }

        public MarkupString RenderFromForm(HttpRequest Request)
        {
            var body = Request.Form["body"];
            // ruleid: vygl.csharp.razor.blazor-markupstring-xss
            return new Microsoft.AspNetCore.Components.MarkupString(body);
        }

        public MarkupString RenderFromHeaders(HttpRequest Request)
        {
            var note = Request.Headers["X-Note"];
            // ruleid: vygl.csharp.razor.blazor-markupstring-xss
            return (Microsoft.AspNetCore.Components.MarkupString)note.ToString();
        }

        public async void EvalViaJSRuntime(string userInput)
        {
            // ruleid: vygl.csharp.razor.blazor-markupstring-xss
            await _js.InvokeAsync<object>("eval", userInput);
        }

        public async void DocumentWriteViaJSRuntime(string userInput)
        {
            // ruleid: vygl.csharp.razor.blazor-markupstring-xss
            await _js.InvokeVoidAsync("document.write", userInput);
        }

        public MarkupString RenderSanitized(string content)
        {
            // ok: vygl.csharp.razor.blazor-markupstring-xss
            return new MarkupString(_sanitizer.Sanitize(content));
        }

        public MarkupString RenderStatic()
        {
            // ok: vygl.csharp.razor.blazor-markupstring-xss
            return new MarkupString("<b>hi</b>");
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose param is not HttpRequest/HttpContext (and not a bare
    // string parameter): the old unanchored rule flagged this; anchored must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineComponent
    {
        public MarkupString RenderBag(ReportBag bag)
        {
            var html = bag.Query["html"];
            // ok: vygl.csharp.razor.blazor-markupstring-xss
            return new MarkupString(html);
        }
    }
}
