using System.Diagnostics;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class DiagnosticsController : ControllerBase
    {
        // --- taint via Query ---
        public IActionResult Ping(HttpRequest request)
        {
            string host = request.Query["host"];
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start("ping", host);
            return Ok();
        }

        // --- taint via Form ---
        public IActionResult Convert(HttpRequest request)
        {
            string opts = request.Form["opts"];
            var psi = new ProcessStartInfo("convert");
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            psi.Arguments = opts;
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start(psi);
            return Ok();
        }

        // --- taint via Headers ---
        public IActionResult HeaderExec(HttpRequest request)
        {
            string tool = request.Headers["X-Tool"];
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start(tool);
            return Ok();
        }

        // --- taint via Cookies ---
        public IActionResult CookieExec(HttpRequest request)
        {
            string arg = request.Cookies["session-cmd"];
            var psi = new ProcessStartInfo("runner");
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            psi.FileName = arg;
            return Ok();
        }

        // --- taint via IFormFile.FileName ---
        public IActionResult Upload(IFormFile file)
        {
            string name = file.FileName;
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start("convert", name);
            return Ok();
        }

        // --- PSI constructor with tainted fileName ---
        public IActionResult PsiCtor(HttpRequest request)
        {
            string exe = request.Query["exe"];
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            var psi = new ProcessStartInfo(exe, "--run");
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start(psi);
            return Ok();
        }

        // --- shell wrapper via cmd /c + tainted arg ---
        public IActionResult ShellWrap(HttpRequest request)
        {
            string cmd = request.Query["cmd"];
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start("cmd.exe", "/c " + cmd);
            return Ok();
        }

        // --- RouteValues taint ---
        public IActionResult RouteExec(HttpRequest request)
        {
            string prog = request.RouteValues["prog"]?.ToString();
            // ruleid: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start(prog);
            return Ok();
        }

        // --- SAFE: ArgumentList.Add from validated input (not tainted via ASP.NET source here) ---
        public IActionResult SafePing()
        {
            var psi = new ProcessStartInfo("ping");
            // ok: vygl.csharp.aspnetcore.command-injection-process-start
            psi.ArgumentList.Add("8.8.8.8");
            Process.Start(psi);
            return Ok();
        }

        // --- SAFE: constant exe + constant args ---
        public IActionResult SafeFixed()
        {
            // ok: vygl.csharp.aspnetcore.command-injection-process-start
            Process.Start("cleanup.exe", "--force");
            return Ok();
        }
    }
}
