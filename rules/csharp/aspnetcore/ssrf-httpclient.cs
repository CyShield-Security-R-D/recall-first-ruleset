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
    }
}
