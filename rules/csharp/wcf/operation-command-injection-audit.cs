using System;

public class OperationCommandInjectionAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.wcf.operation-command-injection-audit
        System.Diagnostics.Process.Start(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.wcf.operation-command-injection-audit
        System.Diagnostics.Process.Start("safe");
    }
}
