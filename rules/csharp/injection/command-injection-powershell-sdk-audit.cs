using System;

public class CommandInjectionPowershellSdkAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.command-injection-powershell-sdk-audit
        ps.AddScript(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.command-injection-powershell-sdk-audit
        ps.AddScript("safe");
    }
}
