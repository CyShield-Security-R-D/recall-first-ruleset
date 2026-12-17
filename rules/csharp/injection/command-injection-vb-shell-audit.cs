using System;

public class CommandInjectionVbShellAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.command-injection-vb-shell-audit
        Microsoft.VisualBasic.Interaction.Shell(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.command-injection-vb-shell-audit
        Microsoft.VisualBasic.Interaction.Shell("safe");
    }
}
