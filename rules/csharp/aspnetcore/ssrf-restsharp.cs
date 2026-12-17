using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;
using RestSharp;

namespace Vigil.Fixtures
{
    [ApiController]
    [Route("api/[controller]")]
    public class RestSharpSsrfController : ControllerBase
    {
        // Tainted base URL flows into RestClient constructor then execute
        public async Task<IActionResult> TaintedBaseUrl(HttpRequest request)
        {
            string baseUrl = request.Query["api_base"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var client = new RestClient(baseUrl);
            var restReq = new RestRequest("endpoint");
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var result = await client.ExecuteAsync(restReq);
            return Content(result.Content);
        }

        // Tainted resource path flows into RestRequest then execute
        public async Task<IActionResult> TaintedResource(HttpRequest request)
        {
            string resource = request.Query["resource"];
            var client = new RestClient("https://api.example.com");
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var restReq = new RestRequest(resource);
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var result = await client.ExecuteAsync(restReq);
            return Content(result.Content);
        }

        // ExecuteGetAsync with tainted request
        public async Task<IActionResult> TaintedGet(HttpRequest request)
        {
            string path = request.Form["path"];
            var client = new RestClient("https://api.example.com");
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var restReq = new RestRequest(path);
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var result = await client.ExecuteGetAsync(restReq);
            return Content(result.Content);
        }

        // ExecutePostAsync with tainted base URL
        public async Task<IActionResult> TaintedPost(HttpRequest request)
        {
            string baseUrl = request.Headers["X-Api-Base"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var client = new RestClient(baseUrl);
            var restReq = new RestRequest("notify");
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var result = await client.ExecutePostAsync(restReq);
            return Content(result.Content);
        }

        // Tainted URL via GetAsync extension
        public async Task<IActionResult> TaintedGetAsync(HttpRequest request)
        {
            string baseUrl = request.Query["endpoint"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var client = new RestClient(baseUrl);
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var result = await client.GetAsync(new RestRequest("data"));
            return Ok(result);
        }

        // --- Safe (ok) variants: constant base URL and resource ---

        public async Task<IActionResult> SafeConstantBase(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-restsharp
            var client = new RestClient("https://api.partner.example");
            var restReq = new RestRequest("data");
            var result = await client.ExecuteAsync(restReq);
            return Content(result.Content);
        }

        public async Task<IActionResult> SafeConstantRequest(HttpRequest request)
        {
            var client = new RestClient("https://api.partner.example");
            // ok: vygl.csharp.aspnetcore.ssrf-restsharp
            var restReq = new RestRequest("items");
            var result = await client.ExecuteGetAsync(restReq);
            return Content(result.Content);
        }

        // --- receiver binding: RestClient recognised by type, whatever its name ---

        public async Task<IActionResult> TypedClient(HttpRequest request, IRestClient partnerApi)
        {
            string resource = request.Query["resource"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var restReq = new RestRequest(resource);
            // ruleid: vygl.csharp.aspnetcore.ssrf-restsharp
            var result = await partnerApi.ExecuteAsync(restReq);
            return Content(result.Content);
        }

        // --- Safe: Execute / GetAsync on a domain service is not a RestSharp call ---

        public async Task<IActionResult> SafeDomainService(HttpRequest request)
        {
            string contentItemId = request.Query["id"];
            // ok: vygl.csharp.aspnetcore.ssrf-restsharp
            var item = await _contentManager.GetAsync(contentItemId);
            // ok: vygl.csharp.aspnetcore.ssrf-restsharp
            _pipeline.Execute(contentItemId);
            return Ok(item);
        }
    }
}
