using System;
using System.Collections.Generic;
using CliWrap;
using Medallion.Shell;
using Microsoft.AspNetCore.Http;
using Microsoft.AspNetCore.Mvc;

namespace Vigil.Fixtures
{
    public class CliWrapRunner
    {
        // --- tainted exe target in Cli.Wrap ---
        public void RunTaintedExe()
        {
            string exe = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap(exe);
            cmd.ExecuteAsync();
        }

        // --- tainted raw-string args (not auto-escaped) ---
        public void RunTaintedArgs()
        {
            string args = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap("ffmpeg").WithArguments(args);
            cmd.ExecuteAsync();
        }

        // --- tainted exe + tainted args (separate variables) ---
        public void RunFullTaint()
        {
            string exe = Console.ReadLine();
            string args = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var wrapped = Cli.Wrap(exe);
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = wrapped.WithArguments(args);
            cmd.ExecuteAsync();
        }

        // --- Medallion.Shell Command.Run with tainted exe ---
        public void MedallionRunTainted()
        {
            string exe = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Command.Run(exe, "arg1");
            cmd.Wait();
        }

        // --- Medallion.Shell Command.Run with tainted args ---
        public void MedallionRunTaintedArgs()
        {
            string arg = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Command.Run("myapp", arg);
            cmd.Wait();
        }

        // --- tainted HttpRequest.Query into Cli.Wrap (anchored via HttpRequest param) ---
        public void RunFromRequest(HttpRequest Request)
        {
            string exe = Request.Query["exe"];
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap(exe);
            cmd.ExecuteAsync();
        }

        // --- tainted HttpContext.Request.Form into WithArguments (anchored via HttpContext param) ---
        public void RunFromContext(HttpContext context)
        {
            string args = context.Request.Form["args"];
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap("ffmpeg").WithArguments(args);
            cmd.ExecuteAsync();
        }

        // --- tainted IFormFile.FileName into Command.Run (anchored via IFormFile param) ---
        public void RunFromUpload(IFormFile upload)
        {
            string name = upload.FileName;
            // ruleid: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Command.Run(name, "arg1");
            cmd.Wait();
        }

        // --- SAFE: fixed exe + IEnumerable<string> args (auto-escaped) ---
        public void SafeWithArgsList()
        {
            var args = new List<string> { "--output", "report.pdf" };
            // ok: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap("pdfgen").WithArguments(args);
            cmd.ExecuteAsync();
        }

        // --- SAFE: fixed exe + fixed string args ---
        public void SafeFixed()
        {
            // ok: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap("cleanup").WithArguments("--force");
            cmd.ExecuteAsync();
        }

        // --- SAFE: .Query/.FileName member on a NON-request object, plain class,
        //     no HttpRequest/HttpContext/IFormFile param — anchor must NOT match. ---
        public void NotARequest(FakeRequest req)
        {
            string exe = req.Query["exe"];
            // ok: vygl.csharp.injection.command-injection-cliwrap
            var cmd = Cli.Wrap(exe);
            cmd.ExecuteAsync();
        }
    }

    // A non-HTTP type that merely happens to expose a Query indexer / FileName.
    public class FakeRequest
    {
        public Dictionary<string, string> Query { get; set; }
        public string FileName { get; set; }
    }
}
