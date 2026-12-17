using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using Flurl;
using Flurl.Http;

namespace Vigil.Fixtures
{
    [ApiController]
    [Route("api/[controller]")]
    public class FlurlSsrfController : ControllerBase
    {
        // Tainted URL string directly chained with Flurl GetAsync
        public async Task<IActionResult> GetAsync(HttpRequest request)
        {
            string url = request.Query["url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await url.GetAsync();
            return Ok(resp.StatusCode);
        }

        // Tainted URL chained with GetStringAsync
        public async Task<IActionResult> GetStringAsync(HttpRequest request)
        {
            string url = request.Query["feed"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            string content = await url.GetStringAsync();
            return Content(content);
        }

        // Tainted URL chained with PostJsonAsync
        public async Task<IActionResult> PostJson(HttpRequest request)
        {
            string url = request.Form["callback"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await url.PostJsonAsync(new { event_type = "ping" });
            return Ok();
        }

        // Tainted URL chained with PutJsonAsync
        public async Task<IActionResult> PutJson(HttpRequest request)
        {
            string url = request.Query["api"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await url.PutJsonAsync(new { status = "updated" });
            return Ok();
        }

        // Tainted URL passed to new Url()
        public async Task<IActionResult> NewUrl(HttpRequest request)
        {
            string url = request.Headers["X-Api-Base"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var flurlUrl = new Url(url);
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await flurlUrl.GetAsync();
            return Ok();
        }

        // Tainted URL into FlurlClient
        public async Task<IActionResult> FlurlClientTainted(HttpRequest request)
        {
            string baseUrl = request.Query["base"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var client = new FlurlClient(baseUrl);
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await client.Request("resource").GetAsync();
            return Ok();
        }

        // Tainted URL chained with DeleteAsync
        public async Task<IActionResult> DeleteAsync(HttpRequest request)
        {
            string url = request.Query["resource"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await url.DeleteAsync();
            return Ok();
        }

        // --- Safe (ok) variants ---

        public async Task<IActionResult> SafeConstantGet(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-flurl
            string content = await "https://api.partner.example/data".GetStringAsync();
            return Content(content);
        }

        public async Task<IActionResult> SafeConstantUrl(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-flurl
            var flurlUrl = new Url("https://api.partner.example");
            var resp = await flurlUrl.GetAsync();
            return Ok();
        }

        // --- Safe: the request value is an argument of a same-named method on a
        //     domain service, not the URL the Flurl extension is called on ---

        public async Task<IActionResult> SafeDomainService(HttpRequest request)
        {
            string contentItemId = request.Query["id"];
            // ok: vygl.csharp.aspnetcore.ssrf-flurl
            var item = await _contentManager.GetAsync(contentItemId);
            // ok: vygl.csharp.aspnetcore.ssrf-flurl
            await _orders.DeleteAsync(contentItemId);
            return Ok(item);
        }

        // --- Safe: constant URL, request data only in the JSON body ---

        public async Task<IActionResult> SafeTaintedBodyOnly(HttpRequest request)
        {
            string note = request.Form["note"];
            // ok: vygl.csharp.aspnetcore.ssrf-flurl
            var resp = await "https://api.partner.example/webhook".PostJsonAsync(new { note = note });
            return Ok();
        }
    }
}
