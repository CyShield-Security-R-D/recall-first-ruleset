using System;
using System.Collections.Generic;
using Microsoft.VisualBasic;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class VbShellRunner
    {
        // --- Interaction.Shell with tainted Console input ---
        public void RunCmd()
        {
            string cmd = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-vb-shell
            Interaction.Shell(cmd);
        }

        // --- Interaction.Shell with tainted string concatenation ---
        public void RunConcat()
        {
            string arg = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-vb-shell
            Interaction.Shell("cmd.exe /c " + arg);
        }

        // --- Interaction.Shell with tainted HttpRequest.Query (anchored via HttpRequest param) ---
        public void RunFromRequest(HttpRequest Request)
        {
            string cmd = Request.Query["cmd"];
            // ruleid: vygl.csharp.injection.command-injection-vb-shell
            Interaction.Shell(cmd);
        }

        // --- Interaction.Shell with tainted HttpContext.Request.Form (anchored via HttpContext param) ---
        public void RunFromContext(HttpContext context)
        {
            string cmd = context.Request.Form["cmd"];
            // ruleid: vygl.csharp.injection.command-injection-vb-shell
            Microsoft.VisualBasic.Interaction.Shell("cmd.exe /c " + cmd);
        }

        // --- SAFE: constant command, no user input ---
        public void SafeShell()
        {
            // ok: vygl.csharp.injection.command-injection-vb-shell
            Interaction.Shell("notepad.exe");
        }

        // --- SAFE: .Query member on a NON-request object, plain class,
        //     no HttpRequest/HttpContext param — anchor must NOT match. ---
        public void NotARequest(FakeRequest req)
        {
            string cmd = req.Query["cmd"];
            // ok: vygl.csharp.injection.command-injection-vb-shell
            Interaction.Shell(cmd);
        }
    }

    // A non-HTTP type that merely happens to expose a Query indexer.
    public class FakeRequest
    {
        public Dictionary<string, string> Query { get; set; }
    }
}
