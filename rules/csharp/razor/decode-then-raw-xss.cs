using Microsoft.AspNetCore.Html;
using System.Net;
using System.Web;

namespace Vigil.Fixtures.Razor
{
    public class DecodeRenderer
    {
        public HtmlString HtmlDecodeRaw(string stored)
        {
            // ruleid: vygl.csharp.razor.decode-then-raw-xss
            return (HtmlString)Html.Raw(HttpUtility.HtmlDecode(stored));
        }

        public HtmlString WebUtilityDecodeRaw(string stored)
        {
            // ruleid: vygl.csharp.razor.decode-then-raw-xss
            return new HtmlString(WebUtility.HtmlDecode(stored));
        }

        public HtmlString UrlDecodeRaw(string stored)
        {
            // ruleid: vygl.csharp.razor.decode-then-raw-xss
            return (HtmlString)Html.Raw(HttpUtility.UrlDecode(stored));
        }

        public HtmlString EncodeRaw(string stored)
        {
            // ok: vygl.csharp.razor.decode-then-raw-xss
            return (HtmlString)Html.Raw(WebUtility.HtmlEncode(stored));
        }

        private dynamic Html;
    }
}
