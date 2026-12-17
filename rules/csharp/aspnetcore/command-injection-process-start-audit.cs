using System;

public class CommandInjectionProcessStartAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.aspnetcore.command-injection-process-start-audit
        System.Diagnostics.Process.Start(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.aspnetcore.command-injection-process-start-audit
        System.Diagnostics.Process.Start("safe");
    }
}
