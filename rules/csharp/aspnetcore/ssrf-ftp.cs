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
    public class FtpSsrfController : ControllerBase
    {
        // Tainted FTP URI via WebRequest.Create
        public IActionResult FtpRequestTainted(HttpRequest request)
        {
            string ftpUri = request.Query["ftp_url"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-ftp
            var ftpReq = (FtpWebRequest)WebRequest.Create(ftpUri);
            ftpReq.Method = WebRequestMethods.Ftp.DownloadFile;
            var response = (FtpWebResponse)ftpReq.GetResponse();
            return Ok();
        }

        // Tainted FTP host concatenated into ftp:// URI
        public IActionResult FtpHostTainted(HttpRequest request)
        {
            string host = request.Query["host"];
            string ftpUri = "ftp://" + host + "/file.txt";
            // ruleid: vygl.csharp.aspnetcore.ssrf-ftp
            var req = (FtpWebRequest)WebRequest.Create(ftpUri);
            req.Method = WebRequestMethods.Ftp.DownloadFile;
            var resp = (FtpWebResponse)req.GetResponse();
            return Ok();
        }

        // Tainted URI wrapped in new Uri
        public IActionResult FtpUriTainted(HttpRequest request)
        {
            string ftpUrl = request.Headers["X-Ftp-Target"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-ftp
            var uri = new Uri(ftpUrl);
            // ruleid: vygl.csharp.aspnetcore.ssrf-ftp
            var req = (FtpWebRequest)WebRequest.Create(uri);
            req.Method = WebRequestMethods.Ftp.ListDirectory;
            var resp = (FtpWebResponse)req.GetResponse();
            return Ok();
        }

        // Form input tainted
        public IActionResult FtpFormTainted(HttpRequest request)
        {
            string target = request.Form["ftp_target"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-ftp
            var ftpReq = (FtpWebRequest)WebRequest.Create(target);
            ftpReq.Method = WebRequestMethods.Ftp.UploadFile;
            return Ok();
        }

        // --- Safe (ok) variants ---

        public IActionResult SafeConstantFtp(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-ftp
            var req = (FtpWebRequest)WebRequest.Create("ftp://files.partner.example/data.csv");
            req.Method = WebRequestMethods.Ftp.DownloadFile;
            return Ok();
        }

        public IActionResult SafeConstantUri(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-ftp
            var uri = new Uri("ftp://files.partner.example/report.csv");
            var req = (FtpWebRequest)WebRequest.Create(uri);
            req.Method = WebRequestMethods.Ftp.DownloadFile;
            return Ok();
        }
    }
}
