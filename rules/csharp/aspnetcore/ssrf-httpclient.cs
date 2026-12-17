using System;
using System.Net.Http;
using System.Net.Http.Json;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class FetchController : ControllerBase
    {
        private static readonly HttpClient _client = new HttpClient();
        private static readonly string[] _allowed = { "api.partner.example" };

        // --- HttpRequest parameter sources ---

        public async Task<IActionResult> Preview(HttpRequest request)
        {
            string url = request.Query["url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.GetAsync(url);
            return Content(await resp.Content.ReadAsStringAsync());
        }

        public async Task<IActionResult> Mirror(HttpRequest request)
        {
            string target = request.Form["target"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            string body = await _client.GetStringAsync(target);
            return Content(body);
        }

        public async Task<IActionResult> FetchBytes(HttpRequest request)
        {
            string target = request.Headers["X-Url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var bytes = await _client.GetByteArrayAsync(target);
            return File(bytes, "application/octet-stream");
        }

        public async Task<IActionResult> FetchStream(HttpRequest request)
        {
            string target = request.Cookies["feed_url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var stream = await _client.GetStreamAsync(target);
            return new FileStreamResult(stream, "application/octet-stream");
        }

        public async Task<IActionResult> PostData(HttpRequest request)
        {
            string target = request.Query["callback"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.PostAsync(target, new StringContent("payload"));
            return Ok();
        }

        public async Task<IActionResult> PutData(HttpRequest request)
        {
            string target = request.Form["endpoint"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.PutAsync(target, new StringContent("data"));
            return Ok();
        }

        public async Task<IActionResult> PatchData(HttpRequest request)
        {
            string target = request.Query["api"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.PatchAsync(target, new StringContent("patch"));
            return Ok();
        }

        public async Task<IActionResult> DeleteData(HttpRequest request)
        {
            string target = request.Query["resource"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.DeleteAsync(target);
            return Ok();
        }

        public async Task<IActionResult> SendMsgTainted(HttpRequest request)
        {
            string target = request.Query["url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var msg = new HttpRequestMessage(HttpMethod.Get, target);
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.SendAsync(msg);
            return Ok();
        }

        public async Task<IActionResult> GetJson(HttpRequest request)
        {
            string target = request.Query["endpoint"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var result = await _client.GetFromJsonAsync<object>(target);
            return Ok(result);
        }

        // --- HttpContext.Request sources ---

        public async Task<IActionResult> FetchViaContext(HttpContext ctx)
        {
            string url = ctx.Request.Query["url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.GetAsync(url);
            return Ok();
        }

        public async Task<IActionResult> FetchViaContextHeader(HttpContext ctx)
        {
            string url = ctx.Request.Headers["X-Redirect"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.PostAsync(url, null);
            return Ok();
        }

        // --- Safe (ok) variants: URL is a compile-time constant ---

        public async Task<IActionResult> SafeConstantUrl(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.GetAsync("https://api.partner.example/data");
            return Content(await resp.Content.ReadAsStringAsync());
        }

        public async Task<IActionResult> SafeConstantPost(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.PostAsync("https://api.partner.example/webhook", new StringContent("{}"));
            return Ok();
        }

        // --- receiver binding: HttpClient recognised by type, whatever its name ---

        public async Task<IActionResult> TypedClient(HttpRequest request, HttpClient downloader)
        {
            string target = request.Query["target"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await downloader.GetAsync(target);
            return Ok();
        }

        // --- Safe: `GetAsync` on a domain service is not an outbound HTTP call ---

        public async Task<IActionResult> SafeDomainService(HttpRequest request)
        {
            string contentItemId = request.Query["id"];
            // ok: vygl.csharp.aspnetcore.ssrf-httpclient
            var item = await _contentManager.GetAsync(contentItemId, VersionOptions.Latest);
            // ok: vygl.csharp.aspnetcore.ssrf-httpclient
            await _orders.DeleteAsync(contentItemId);
            return Ok(item);
        }

        // --- Safe: the request data is the body, the URL is constant ---

        public async Task<IActionResult> SafeTaintedBodyOnly(HttpRequest request)
        {
            string note = request.Form["note"];
            // ok: vygl.csharp.aspnetcore.ssrf-httpclient
            var resp = await _client.PostAsync("https://api.partner.example/webhook", new StringContent(note));
            return Ok();
        }
    }
}

// ── review: HTTP clients the first receiver binding did not recognise ────────
public class ReviewHttpClientReceivers
{
    private readonly IHttpClientFactory _factory;
    private readonly HttpClient _api;

    public async Task FactoryLocal(HttpRequest request)
    {
        string target = request.Query["url"];
        var gw = _factory.CreateClient("gateway");
        // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
        await gw.GetStringAsync(target);
    }

    public async Task NamedArgument(HttpRequest request)
    {
        string target = request.Query["url"];
        // ruleid: vygl.csharp.aspnetcore.ssrf-httpclient
        await _api.PostAsync(requestUri: target, content: null);
    }

    public async Task BodyToConstantUrl(HttpRequest request)
    {
        string note = request.Query["note"];
        var gw = _factory.CreateClient("gateway");
        // ok: vygl.csharp.aspnetcore.ssrf-httpclient
        await gw.PostAsync("https://audit.internal.example/notes", new StringContent(note));
    }
}
