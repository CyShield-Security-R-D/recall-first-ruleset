using System.Net;
using System.Net.Mail;
using System.Threading.Tasks;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    [ApiController]
    [Route("api/[controller]")]
    public class SmtpSsrfController : ControllerBase
    {
        // Tainted SMTP host from query string into SmtpClient constructor
        public IActionResult SendEmailTaintedHost(HttpRequest request)
        {
            string host = request.Query["smtp_host"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-smtpclient
            using var smtp = new SmtpClient(host);
            smtp.Send("from@example.com", "to@example.com", "Subject", "Body");
            return Ok();
        }

        // Tainted SMTP host and port
        public IActionResult SendEmailTaintedHostPort(HttpRequest request)
        {
            string host = request.Form["relay"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-smtpclient
            using var smtp = new SmtpClient(host, 25);
            smtp.Send("from@example.com", "to@example.com", "Subject", "Body");
            return Ok();
        }

        // Tainted host via property assignment
        public IActionResult SendEmailPropertyAssignment(HttpRequest request)
        {
            string host = request.Headers["X-Smtp-Host"];
            using var smtp = new SmtpClient();
            // ruleid: vygl.csharp.aspnetcore.ssrf-smtpclient
            smtp.Host = host;
            smtp.Send("from@example.com", "to@example.com", "Subject", "Body");
            return Ok();
        }

        // HttpContext source variant
        public IActionResult SendEmailViaContext(HttpContext ctx)
        {
            string host = ctx.Request.Query["smtp_relay"];
            // ruleid: vygl.csharp.aspnetcore.ssrf-smtpclient
            using var smtp = new SmtpClient(host);
            smtp.Send("from@example.com", "to@example.com", "Subj", "Body");
            return Ok();
        }

        // --- Safe (ok) variants ---

        public IActionResult SafeConstantHost(HttpRequest request)
        {
            // ok: vygl.csharp.aspnetcore.ssrf-smtpclient
            using var smtp = new SmtpClient("mail.example.com", 587);
            smtp.Send("from@example.com", "to@example.com", "Subject", "Body");
            return Ok();
        }

        public IActionResult SafeConstantProperty(HttpRequest request)
        {
            using var smtp = new SmtpClient();
            // ok: vygl.csharp.aspnetcore.ssrf-smtpclient
            smtp.Host = "mail.example.com";
            smtp.Send("from@example.com", "to@example.com", "Subject", "Body");
            return Ok();
        }
    }
}
