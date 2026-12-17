using Microsoft.AspNetCore.Html;
using Microsoft.AspNetCore.Mvc.Rendering;
using Ganss.Xss;

namespace Vigil.Fixtures.Razor
{
    public class ArticleView
    {
        private readonly IHtmlHelper Html;
        private readonly HtmlSanitizer _sanitizer = new HtmlSanitizer();

        public IHtmlContent RenderBody(string body)
        {
            // ruleid: vygl.csharp.razor.model-property-html-raw-xss
            return Html.Raw(body);
        }

        public IHtmlContent RenderSummary(int id, string summary)
        {
            // ruleid: vygl.csharp.razor.model-property-html-raw-xss
            return new HtmlString(summary);
        }

        public IHtmlContent RenderSafe(string body)
        {
            // ok: vygl.csharp.razor.model-property-html-raw-xss
            return Html.Raw(_sanitizer.Sanitize(body));
        }

        public IHtmlContent RenderStatic()
        {
            // ok: vygl.csharp.razor.model-property-html-raw-xss
            return Html.Raw("<i>n/a</i>");
        }
    }
}
