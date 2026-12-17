using System;
using System.Net;
using System.IO;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    [ApiController]
    [Route("api/[controller]")]
    public class LegacyFetchController : ControllerBase
    {
        // WebRequest.Create with tainted URL
        public IActionResult WebRequestCreate(HttpRequest request)
        {
            string url = request.Query["url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            var wr = WebRequest.Create(url);
            var resp = wr.GetResponse();
            return Ok();
        }

        // WebRequest.CreateHttp with tainted URL
        public IActionResult WebRequestCreateHttp(HttpRequest request)
        {
            string url = request.Form["target"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            var hwr = (HttpWebRequest)WebRequest.CreateHttp(url);
            var resp = hwr.GetResponse();
            return Ok();
        }

        // WebClient.DownloadString
        public IActionResult DownloadString(HttpRequest request)
        {
            string url = request.Query["feed"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            string content = wc.DownloadString(url);
            return Content(content);
        }

        // WebClient.DownloadStringTaskAsync
        public async Task<IActionResult> DownloadStringAsync(HttpRequest request)
        {
            string url = request.Query["feed"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            string content = await wc.DownloadStringTaskAsync(url);
            return Content(content);
        }

        // WebClient.DownloadData
        public IActionResult DownloadData(HttpRequest request)
        {
            string url = request.Query["resource"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            byte[] data = wc.DownloadData(url);
            return File(data, "application/octet-stream");
        }

        // WebClient.OpenRead
        public IActionResult OpenRead(HttpRequest request)
        {
            string url = request.Headers["X-Source"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            Stream s = wc.OpenRead(url);
            return new FileStreamResult(s, "application/octet-stream");
        }

        // WebClient.UploadString
        public IActionResult UploadString(HttpRequest request)
        {
            string url = request.Query["webhook"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            wc.UploadString(url, "POST", "payload");
            return Ok();
        }

        // WebClient.UploadData
        public IActionResult UploadData(HttpRequest request)
        {
            string url = request.Query["callback"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            wc.UploadData(url, new byte[] { 1, 2, 3 });
            return Ok();
        }

        // HttpContext source variant
        public IActionResult FetchViaContext(HttpContext ctx)
        {
            string url = ctx.Request.Query["url"];
            using var wc = new WebClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            string data = wc.DownloadString(url);
            return Content(data);
        }

        // --- Safe (ok) variants: constant URL ---

        public IActionResult SafeConstant(HttpRequest request)
        {
            using var wc = new WebClient();
            // ok: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            string data = wc.DownloadString("https://api.partner.example/data");
            return Content(data);
        }

        public IActionResult SafeWebRequestConstant(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-webclient-webrequest
            var wr = WebRequest.Create("https://api.partner.example/status");
            var resp = wr.GetResponse();
            return Ok();
        }
    }
}
