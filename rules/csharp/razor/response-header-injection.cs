namespace Vigil.Fixtures.Razor
{
    public class HeaderController
    {
        public void SetLanguage(HttpRequest Request, HttpResponse Response)
        {
            var lang = Request.Query["lang"];
            // ruleid: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("Content-Language", lang);
        }

        public void AppendCustom(HttpRequest Request, HttpResponse Response)
        {
            var tag = Request.Form["tag"];
            // ruleid: vygl.csharp.razor.response-header-injection
            Response.AppendHeader("X-Tag", tag);
        }

        public void SetCookie(HttpRequest Request, HttpResponse Response)
        {
            var pref = Request.Query["pref"];
            // ruleid: vygl.csharp.razor.response-header-injection
            Response.Cookies.Append("pref", pref);
        }

        public void SafeStrip(HttpRequest Request, HttpResponse Response)
        {
            var lang = Request.Query["lang"].Replace("\r\n", "");
            // ok: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("Content-Language", lang);
        }

        public void SafeStatic(HttpResponse Response)
        {
            // ok: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("X-Frame-Options", "DENY");
        }
    }

    // A source-shaped member (.Query[...]) on a NON-request object, in a plain
    // class method whose params are not HttpRequest/HttpContext: the old unanchored
    // rule flagged this; the anchored rule must not.
    public class ReportBag
    {
        public System.Collections.Generic.Dictionary<string, string> Query { get; set; }
    }

    public class OfflineHeaderWriter
    {
        public void SetLanguage(ReportBag bag, HttpResponse Response)
        {
            var lang = bag.Query["lang"];
            // ok: vygl.csharp.razor.response-header-injection
            Response.Headers.Add("Content-Language", lang);
        }
    }

    // Receiver binding: only headers/cookies of the HTTP *response* are sinks.
    public class ReceiverBinding
    {
        public void Relay(HttpRequest request, HttpContext httpContext, System.Net.Http.HttpRequestMessage outbound)
        {
            string lang = request.Query["lang"];
            // ruleid: vygl.csharp.razor.response-header-injection
            httpContext.Response.Headers.Append("Content-Language", lang);
            // An outbound client request's headers are not the response to the caller.
            // ok: vygl.csharp.razor.response-header-injection
            outbound.Headers.Add("Accept-Language", lang);
            // ok: vygl.csharp.razor.response-header-injection
            _catalog.Headers.Add("lang", lang);
        }
    }
}

// ── review: response objects the first receiver-name binding did not recognise
public class ReviewHeaderReceivers
{
    public void TypedParameter(HttpRequest request, HttpResponse http)
    {
        string v = request.Query["v"];
        // ruleid: vygl.csharp.razor.response-header-injection
        http.Headers.Add("X-Trace", v);
        // ruleid: vygl.csharp.razor.response-header-injection
        http.Cookies.Append("last", v);
    }

    public HttpResponseMessage WebApiMessage(HttpRequest request)
    {
        string v = request.Query["v"];
        var result = new HttpResponseMessage();
        // ruleid: vygl.csharp.razor.response-header-injection
        result.Headers.Add("X-Trace", v);
        return result;
    }

    public void NotAResponse(HttpRequest request, MailMessage mail)
    {
        string v = request.Query["v"];
        // ok: vygl.csharp.razor.response-header-injection
        mail.Headers.Add("X-Trace", v);
    }
}
