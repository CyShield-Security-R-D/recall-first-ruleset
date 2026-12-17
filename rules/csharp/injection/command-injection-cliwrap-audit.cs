using System;

public class CommandInjectionCliwrapAudit
{
    public void Bad(string taint)
    {
        // ruleid: vygl.csharp.injection.command-injection-cliwrap-audit
        CliWrap.Cli.Wrap(taint);
    }

    public void Good()
    {
        // ok: vygl.csharp.injection.command-injection-cliwrap-audit
        CliWrap.Cli.Wrap("safe");
    }
}
