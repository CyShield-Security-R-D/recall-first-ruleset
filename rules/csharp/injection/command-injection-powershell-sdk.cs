using System;
using System.Collections.Generic;
using System.Management.Automation;
using System.Management.Automation.Runspaces;
using Microsoft.AspNetCore.Http;

namespace Vigil.Fixtures
{
    public class PowerShellRunner
    {
        // --- AddScript with tainted Console.ReadLine() ---
        public void RunScript()
        {
            string script = Console.ReadLine();
            var ps = PowerShell.Create();
            // ruleid: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddScript(script);
            ps.Invoke();
        }

        // --- AddCommand with tainted input ---
        public void RunCommand()
        {
            string cmd = Console.ReadLine();
            var ps = PowerShell.Create();
            // ruleid: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddCommand(cmd);
            ps.Invoke();
        }

        // --- ScriptBlock.Create with tainted input ---
        public void RunScriptBlock()
        {
            string code = Console.ReadLine();
            // ruleid: vygl.csharp.injection.command-injection-powershell-sdk
            var sb = ScriptBlock.Create(code);
            sb.Invoke();
        }

        // --- Runspace.CreatePipeline with tainted input ---
        public void RunPipeline()
        {
            string pipeline = Console.ReadLine();
            var runspace = RunspaceFactory.CreateRunspace();
            runspace.Open();
            // ruleid: vygl.csharp.injection.command-injection-powershell-sdk
            var pipe = runspace.CreatePipeline(pipeline);
            pipe.Invoke();
        }

        // --- AddScript with tainted HttpRequest.Query (anchored via HttpRequest param) ---
        public void RunFromRequest(HttpRequest Request)
        {
            string script = Request.Query["script"];
            var ps = PowerShell.Create();
            // ruleid: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddScript(script);
            ps.Invoke();
        }

        // --- AddCommand with tainted HttpContext.Request.Form (anchored via HttpContext param) ---
        public void RunFromContext(HttpContext context)
        {
            string cmd = context.Request.Form["cmd"];
            var ps = PowerShell.Create();
            // ruleid: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddCommand(cmd);
            ps.Invoke();
        }

        // --- SAFE: fixed script string ---
        public void SafeScript()
        {
            var ps = PowerShell.Create();
            // ok: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddScript("Get-Process -Name svchost");
            ps.Invoke();
        }

        // --- SAFE: fixed command with allowlisted param value ---
        public void SafeCommand()
        {
            var ps = PowerShell.Create();
            // ok: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddCommand("Get-Date");
            ps.Invoke();
        }

        // --- SAFE: .Query member on a NON-request object, plain class,
        //     no HttpRequest/HttpContext param — anchor must NOT match. ---
        public void NotARequest(FakeRequest req)
        {
            string script = req.Query["script"];
            var ps = PowerShell.Create();
            // ok: vygl.csharp.injection.command-injection-powershell-sdk
            ps.AddScript(script);
            ps.Invoke();
        }
    }

    // A non-HTTP type that merely happens to expose a Query indexer.
    public class FakeRequest
    {
        public Dictionary<string, string> Query { get; set; }
    }
}
